"""
API Serializers for content models
"""
from rest_framework import serializers
from .models import (
    Category, City, Article, Attraction, Recipe,
    Event, Accommodation, TravelGuide
)


class CategorySerializer(serializers.ModelSerializer):
    children = serializers.SerializerMethodField()
    article_count = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = [
            'id', 'name', 'slug', 'description', 'icon',
            'parent', 'children', 'order', 'article_count',
            'is_active', 'meta_description', 'created_at', 'updated_at'
        ]

    def get_children(self, obj):
        children = obj.children.filter(is_active=True)
        return CategorySerializer(children, many=True).data

    def get_article_count(self, obj):
        return obj.articles.filter(status='published').count()


class CitySerializer(serializers.ModelSerializer):
    attraction_count = serializers.SerializerMethodField()
    article_count = serializers.SerializerMethodField()

    class Meta:
        model = City
        fields = [
            'id', 'name', 'slug', 'arabic_name', 'french_name',
            'description', 'short_description', 'region', 'population',
            'area_km2', 'latitude', 'longitude', 'altitude',
            'climate_type', 'avg_temp_summer', 'avg_temp_winter',
            'best_time_to_visit', 'main_attractions',
            'featured_image', 'gallery_images',
            'attraction_count', 'article_count',
            'is_featured', 'view_count',
            'meta_title', 'meta_description', 'meta_keywords',
            'created_at', 'updated_at'
        ]

    def get_attraction_count(self, obj):
        return obj.attractions.filter(is_active=True).count()

    def get_article_count(self, obj):
        return obj.articles.filter(status='published').count()


class CityListSerializer(serializers.ModelSerializer):
    """Lighter serializer for list views"""
    class Meta:
        model = City
        fields = [
            'id', 'name', 'slug', 'short_description', 'region',
            'featured_image', 'is_featured', 'view_count'
        ]


class ArticleSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    city_name = serializers.CharField(source='city.name', read_only=True)
    tag_list = serializers.SerializerMethodField()

    class Meta:
        model = Article
        fields = [
            'id', 'title', 'slug', 'subtitle', 'excerpt', 'content',
            'category', 'category_name', 'city', 'city_name',
            'tags', 'tag_list',
            'featured_image', 'featured_video_url', 'gallery_images',
            'author_name', 'status', 'is_featured',
            'publish_date', 'view_count', 'share_count',
            'meta_title', 'meta_description', 'meta_keywords',
            'created_at', 'updated_at'
        ]

    def get_tag_list(self, obj):
        return [tag.name for tag in obj.tags.all()]


class ArticleListSerializer(serializers.ModelSerializer):
    """Lighter serializer for list views"""
    category_name = serializers.CharField(source='category.name', read_only=True)
    city_name = serializers.CharField(source='city.name', read_only=True, allow_null=True)

    class Meta:
        model = Article
        fields = [
            'id', 'title', 'slug', 'excerpt',
            'category', 'category_name', 'city_name',
            'featured_image', 'author_name',
            'is_featured', 'publish_date', 'view_count'
        ]


class AttractionSerializer(serializers.ModelSerializer):
    city_name = serializers.CharField(source='city.name', read_only=True)

    class Meta:
        model = Attraction
        fields = [
            'id', 'name', 'slug', 'arabic_name',
            'description', 'short_description',
            'attraction_type', 'city', 'city_name',
            'address', 'latitude', 'longitude',
            'opening_hours', 'entry_fee', 'best_time_to_visit', 'duration',
            'phone', 'email', 'website',
            'featured_image', 'gallery_images',
            'rating', 'review_count',
            'is_featured', 'view_count',
            'meta_title', 'meta_description',
            'created_at', 'updated_at'
        ]


class AttractionListSerializer(serializers.ModelSerializer):
    """Lighter serializer for list views"""
    city_name = serializers.CharField(source='city.name', read_only=True)

    class Meta:
        model = Attraction
        fields = [
            'id', 'name', 'slug', 'short_description',
            'attraction_type', 'city_name',
            'featured_image', 'rating', 'is_featured', 'view_count'
        ]


class RecipeSerializer(serializers.ModelSerializer):
    city_name = serializers.CharField(source='city.name', read_only=True, allow_null=True)

    class Meta:
        model = Recipe
        fields = [
            'id', 'name', 'slug', 'arabic_name',
            'description', 'history',
            'meal_type', 'difficulty', 'prep_time', 'cook_time', 'servings',
            'ingredients', 'instructions',
            'calories', 'nutritional_info',
            'region', 'city', 'city_name',
            'featured_image', 'gallery_images', 'video_url',
            'rating', 'review_count', 'view_count',
            'is_featured',
            'meta_title', 'meta_description',
            'created_at', 'updated_at'
        ]


class RecipeListSerializer(serializers.ModelSerializer):
    """Lighter serializer for list views"""
    class Meta:
        model = Recipe
        fields = [
            'id', 'name', 'slug', 'meal_type', 'difficulty',
            'prep_time', 'cook_time', 'featured_image',
            'rating', 'is_featured', 'view_count'
        ]


class EventSerializer(serializers.ModelSerializer):
    city_name = serializers.CharField(source='city.name', read_only=True)

    class Meta:
        model = Event
        fields = [
            'id', 'name', 'slug', 'arabic_name',
            'description', 'short_description',
            'event_type', 'city', 'city_name',
            'is_recurring', 'recurrence_info', 'start_date', 'end_date',
            'venue', 'address', 'website', 'phone', 'email',
            'featured_image', 'gallery_images',
            'is_featured', 'view_count',
            'meta_title', 'meta_description',
            'created_at', 'updated_at'
        ]


class EventListSerializer(serializers.ModelSerializer):
    """Lighter serializer for list views"""
    city_name = serializers.CharField(source='city.name', read_only=True)

    class Meta:
        model = Event
        fields = [
            'id', 'name', 'slug', 'short_description',
            'event_type', 'city_name', 'start_date',
            'featured_image', 'is_featured', 'view_count'
        ]


class AccommodationSerializer(serializers.ModelSerializer):
    city_name = serializers.CharField(source='city.name', read_only=True)

    class Meta:
        model = Accommodation
        fields = [
            'id', 'name', 'slug', 'description', 'short_description',
            'accommodation_type', 'city', 'city_name',
            'address', 'latitude', 'longitude',
            'star_rating', 'price_range', 'amenities',
            'phone', 'email', 'website', 'booking_url',
            'featured_image', 'gallery_images',
            'rating', 'review_count',
            'is_featured', 'view_count',
            'meta_title', 'meta_description',
            'created_at', 'updated_at'
        ]


class AccommodationListSerializer(serializers.ModelSerializer):
    """Lighter serializer for list views"""
    city_name = serializers.CharField(source='city.name', read_only=True)

    class Meta:
        model = Accommodation
        fields = [
            'id', 'name', 'slug', 'short_description',
            'accommodation_type', 'city_name', 'star_rating', 'price_range',
            'featured_image', 'rating', 'is_featured', 'view_count'
        ]


class TravelGuideSerializer(serializers.ModelSerializer):
    city_name = serializers.CharField(source='city.name', read_only=True, allow_null=True)

    class Meta:
        model = TravelGuide
        fields = [
            'id', 'title', 'slug', 'guide_type',
            'content', 'excerpt',
            'city', 'city_name',
            'duration', 'budget_estimate', 'best_season',
            'featured_image',
            'is_featured', 'view_count',
            'meta_title', 'meta_description',
            'created_at', 'updated_at'
        ]


class TravelGuideListSerializer(serializers.ModelSerializer):
    """Lighter serializer for list views"""
    city_name = serializers.CharField(source='city.name', read_only=True, allow_null=True)

    class Meta:
        model = TravelGuide
        fields = [
            'id', 'title', 'slug', 'guide_type', 'excerpt',
            'city_name', 'featured_image', 'is_featured', 'view_count'
        ]
