"""
API Serializers for sponsor models
"""
from rest_framework import serializers
from .models import SponsorTier, Sponsor, SponsorPlacement, SponsorshipInquiry


class SponsorTierSerializer(serializers.ModelSerializer):
    class Meta:
        model = SponsorTier
        fields = [
            'id', 'name', 'slug', 'description',
            'price_monthly', 'price_yearly', 'benefits',
            'can_add_description', 'can_add_links', 'featured_on_homepage',
            'priority'
        ]


class SponsorSerializer(serializers.ModelSerializer):
    tier_name = serializers.CharField(source='tier.name', read_only=True)

    class Meta:
        model = Sponsor
        fields = [
            'id', 'name', 'slug', 'description',
            'website', 'tier', 'tier_name',
            'logo', 'banner', 'target_url',
            'show_on_homepage', 'show_on_articles', 'show_on_sidebar'
        ]


class SponsorPlacementSerializer(serializers.ModelSerializer):
    sponsor = SponsorSerializer(read_only=True)

    class Meta:
        model = SponsorPlacement
        fields = [
            'id', 'sponsor', 'placement_type', 'order'
        ]


class SponsorshipInquirySerializer(serializers.ModelSerializer):
    interested_tier_name = serializers.CharField(source='interested_tier.name', read_only=True)

    class Meta:
        model = SponsorshipInquiry
        fields = [
            'id', 'company_name', 'contact_person', 'email', 'phone', 'website',
            'interested_tier', 'interested_tier_name', 'message', 'budget_range'
        ]
        read_only_fields = ['id']

    def create(self, validated_data):
        # Create inquiry
        inquiry = SponsorshipInquiry.objects.create(**validated_data)
        # Here you could add email notification logic
        return inquiry
