"""
API Views for sponsor models
"""
from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.utils import timezone
from .models import SponsorTier, Sponsor, SponsorPlacement, SponsorshipInquiry
from .serializers import (
    SponsorTierSerializer, SponsorSerializer,
    SponsorPlacementSerializer, SponsorshipInquirySerializer
)


class SponsorTierViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for sponsor tiers"""
    queryset = SponsorTier.objects.filter(is_active=True)
    serializer_class = SponsorTierSerializer
    lookup_field = 'slug'
    ordering = ['priority', 'name']


class SponsorViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for sponsors"""
    serializer_class = SponsorSerializer
    lookup_field = 'slug'
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['tier', 'show_on_homepage']
    ordering = ['-created_at']

    def get_queryset(self):
        """Only return active sponsors"""
        today = timezone.now().date()
        return Sponsor.objects.filter(
            status='active',
            start_date__lte=today,
            end_date__gte=today
        )

    @action(detail=True, methods=['post'])
    def track_impression(self, request, slug=None):
        """Track sponsor impression"""
        sponsor = self.get_object()
        sponsor.increment_impressions()
        return Response({'status': 'impression tracked'})

    @action(detail=True, methods=['post'])
    def track_click(self, request, slug=None):
        """Track sponsor click"""
        sponsor = self.get_object()
        sponsor.increment_clicks()
        return Response({'status': 'click tracked', 'url': sponsor.target_url})


class SponsorPlacementViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for sponsor placements"""
    serializer_class = SponsorPlacementSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['placement_type']
    ordering = ['order', '-created_at']

    def get_queryset(self):
        """Only return active placements for active sponsors"""
        today = timezone.now().date()
        return SponsorPlacement.objects.filter(
            is_active=True,
            sponsor__status='active',
            sponsor__start_date__lte=today,
            sponsor__end_date__gte=today
        ).select_related('sponsor', 'sponsor__tier')


class SponsorshipInquiryViewSet(viewsets.ModelViewSet):
    """API endpoint for sponsorship inquiries"""
    queryset = SponsorshipInquiry.objects.all()
    serializer_class = SponsorshipInquirySerializer
    http_method_names = ['post']  # Only allow creating inquiries via API

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(
            {'message': 'Thank you for your inquiry! We will contact you soon.'},
            status=status.HTTP_201_CREATED,
            headers=headers
        )
