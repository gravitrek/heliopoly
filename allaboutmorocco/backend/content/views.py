"""
API Views for content models
"""
from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q
from .models import (
    Category, City, Article, Attraction, Recipe,
    Event, Accommodation, TravelGuide
)
from .serializers import (
    CategorySerializer, CitySerializer, CityListSerializer,
    ArticleSerializer, ArticleListSerializer,
    AttractionSerializer, AttractionListSerializer,
    RecipeSerializer, RecipeListSerializer,
    EventSerializer, EventListSerializer,
    AccommodationSerializer, AccommodationListSerializer,
    TravelGuideSerializer, TravelGuideListSerializer
)


class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for categories"""
    queryset = Category.objects.filter(is_active=True)
    serializer_class = CategorySerializer
    lookup_field = 'slug'
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'order']
    ordering = ['order', 'name']


class CityViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for cities"""
    queryset = City.objects.filter(is_active=True)
    lookup_field = 'slug'
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['region', 'is_featured']
    search_fields = ['name', 'arabic_name', 'french_name', 'description']
    ordering_fields = ['name', 'population', 'view_count']
    ordering = ['name']

    def get_serializer_class(self):
        if self.action == 'list':
            return CityListSerializer
        return CitySerializer

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        # Increment view count
        instance.view_count += 1
        instance.save(update_fields=['view_count'])
        serializer = self.get_serializer(instance)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def articles(self, request, slug=None):
        """Get articles for this city"""
        city = self.get_object()
        articles = Article.objects.filter(
            city=city,
            status='published'
        ).order_by('-publish_date')[:20]
        serializer = ArticleListSerializer(articles, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def attractions(self, request, slug=None):
        """Get attractions for this city"""
        city = self.get_object()
        attractions = Attraction.objects.filter(
            city=city,
            is_active=True
        ).order_by('-is_featured', '-view_count')[:20]
        serializer = AttractionListSerializer(attractions, many=True)
        return Response(serializer.data)


class ArticleViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for articles"""
    queryset = Article.objects.filter(status='published')
    lookup_field = 'slug'
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'city', 'is_featured', 'author_name']
    search_fields = ['title', 'subtitle', 'excerpt', 'content']
    ordering_fields = ['publish_date', 'view_count', 'title']
    ordering = ['-publish_date']

    def get_serializer_class(self):
        if self.action == 'list':
            return ArticleListSerializer
        return ArticleSerializer

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        # Increment view count
        instance.view_count += 1
        instance.save(update_fields=['view_count'])
        serializer = self.get_serializer(instance)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def related(self, request, slug=None):
        """Get related articles"""
        article = self.get_object()
        related = article.related_articles.filter(status='published')[:5]
        if related.count() < 5:
            # Get more from same category
            additional = Article.objects.filter(
                category=article.category,
                status='published'
            ).exclude(id=article.id)[:5 - related.count()]
            related = list(related) + list(additional)
        serializer = ArticleListSerializer(related, many=True)
        return Response(serializer.data)


class AttractionViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for attractions"""
    queryset = Attraction.objects.filter(is_active=True)
    lookup_field = 'slug'
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['attraction_type', 'city', 'is_featured']
    search_fields = ['name', 'arabic_name', 'description', 'short_description']
    ordering_fields = ['name', 'rating', 'view_count']
    ordering = ['-is_featured', '-rating']

    def get_serializer_class(self):
        if self.action == 'list':
            return AttractionListSerializer
        return AttractionSerializer

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        # Increment view count
        instance.view_count += 1
        instance.save(update_fields=['view_count'])
        serializer = self.get_serializer(instance)
        return Response(serializer.data)


class RecipeViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for recipes"""
    queryset = Recipe.objects.filter(is_active=True)
    lookup_field = 'slug'
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['meal_type', 'difficulty', 'city', 'is_featured']
    search_fields = ['name', 'arabic_name', 'description']
    ordering_fields = ['name', 'rating', 'view_count', 'prep_time']
    ordering = ['-is_featured', '-rating']

    def get_serializer_class(self):
        if self.action == 'list':
            return RecipeListSerializer
        return RecipeSerializer

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        # Increment view count
        instance.view_count += 1
        instance.save(update_fields=['view_count'])
        serializer = self.get_serializer(instance)
        return Response(serializer.data)


class EventViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for events"""
    queryset = Event.objects.filter(is_active=True)
    lookup_field = 'slug'
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['event_type', 'city', 'is_featured', 'is_recurring']
    search_fields = ['name', 'arabic_name', 'description', 'short_description']
    ordering_fields = ['name', 'start_date', 'view_count']
    ordering = ['start_date']

    def get_serializer_class(self):
        if self.action == 'list':
            return EventListSerializer
        return EventSerializer

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        # Increment view count
        instance.view_count += 1
        instance.save(update_fields=['view_count'])
        serializer = self.get_serializer(instance)
        return Response(serializer.data)


class AccommodationViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for accommodations"""
    queryset = Accommodation.objects.filter(is_active=True)
    lookup_field = 'slug'
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['accommodation_type', 'city', 'star_rating', 'is_featured']
    search_fields = ['name', 'description', 'short_description', 'address']
    ordering_fields = ['name', 'rating', 'view_count', 'star_rating']
    ordering = ['-is_featured', '-rating']

    def get_serializer_class(self):
        if self.action == 'list':
            return AccommodationListSerializer
        return AccommodationSerializer

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        # Increment view count
        instance.view_count += 1
        instance.save(update_fields=['view_count'])
        serializer = self.get_serializer(instance)
        return Response(serializer.data)


class TravelGuideViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for travel guides"""
    queryset = TravelGuide.objects.filter(is_active=True)
    lookup_field = 'slug'
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['guide_type', 'city', 'is_featured']
    search_fields = ['title', 'content', 'excerpt']
    ordering_fields = ['title', 'view_count', 'created_at']
    ordering = ['-created_at']

    def get_serializer_class(self):
        if self.action == 'list':
            return TravelGuideListSerializer
        return TravelGuideSerializer

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        # Increment view count
        instance.view_count += 1
        instance.save(update_fields=['view_count'])
        serializer = self.get_serializer(instance)
        return Response(serializer.data)


@action(detail=False, methods=['get'])
def search_all(request):
    """Global search across all content types"""
    query = request.query_params.get('q', '')
    if not query:
        return Response({'error': 'Search query required'}, status=status.HTTP_400_BAD_REQUEST)

    results = {
        'articles': ArticleListSerializer(
            Article.objects.filter(
                Q(title__icontains=query) | Q(content__icontains=query),
                status='published'
            )[:10],
            many=True
        ).data,
        'cities': CityListSerializer(
            City.objects.filter(
                Q(name__icontains=query) | Q(description__icontains=query),
                is_active=True
            )[:10],
            many=True
        ).data,
        'attractions': AttractionListSerializer(
            Attraction.objects.filter(
                Q(name__icontains=query) | Q(description__icontains=query),
                is_active=True
            )[:10],
            many=True
        ).data,
        'recipes': RecipeListSerializer(
            Recipe.objects.filter(
                Q(name__icontains=query) | Q(description__icontains=query),
                is_active=True
            )[:10],
            many=True
        ).data,
    }

    return Response(results)
