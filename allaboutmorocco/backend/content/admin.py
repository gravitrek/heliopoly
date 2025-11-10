"""
Admin configuration for content models
"""
from django.contrib import admin
from django.utils.html import format_html
from import_export.admin import ImportExportModelAdmin
from .models import (
    Category, City, Article, Attraction, Recipe,
    Event, Accommodation, TravelGuide
)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'parent', 'order', 'is_active', 'created_at']
    list_filter = ['is_active', 'parent']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    ordering = ['order', 'name']


@admin.register(City)
class CityAdmin(ImportExportModelAdmin):
    list_display = ['name', 'region', 'population', 'is_featured', 'view_count', 'created_at']
    list_filter = ['is_featured', 'is_active', 'region']
    search_fields = ['name', 'arabic_name', 'french_name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ['view_count', 'created_at', 'updated_at']
    fieldsets = (
        ('Basic Info', {
            'fields': ('name', 'slug', 'arabic_name', 'french_name', 'short_description', 'description')
        }),
        ('Geographic Info', {
            'fields': ('region', 'population', 'area_km2', 'latitude', 'longitude', 'altitude')
        }),
        ('Climate', {
            'fields': ('climate_type', 'avg_temp_summer', 'avg_temp_winter')
        }),
        ('Tourism', {
            'fields': ('best_time_to_visit', 'main_attractions')
        }),
        ('Media', {
            'fields': ('featured_image', 'gallery_images')
        }),
        ('SEO', {
            'fields': ('meta_title', 'meta_description', 'meta_keywords')
        }),
        ('Status', {
            'fields': ('is_featured', 'is_active', 'view_count', 'created_at', 'updated_at')
        }),
    )


@admin.register(Article)
class ArticleAdmin(ImportExportModelAdmin):
    list_display = ['title', 'category', 'city', 'status', 'is_featured', 'view_count', 'publish_date']
    list_filter = ['status', 'is_featured', 'category', 'publish_date']
    search_fields = ['title', 'subtitle', 'content', 'excerpt']
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ['view_count', 'share_count', 'created_at', 'updated_at']
    filter_horizontal = ['related_articles']
    date_hierarchy = 'publish_date'

    fieldsets = (
        ('Basic Info', {
            'fields': ('title', 'slug', 'subtitle', 'excerpt', 'content')
        }),
        ('Categorization', {
            'fields': ('category', 'city', 'tags')
        }),
        ('Media', {
            'fields': ('featured_image', 'featured_video_url', 'gallery_images')
        }),
        ('Author', {
            'fields': ('author_name',)
        }),
        ('SEO', {
            'fields': ('meta_title', 'meta_description', 'meta_keywords')
        }),
        ('Publishing', {
            'fields': ('status', 'is_featured', 'publish_date')
        }),
        ('Analytics', {
            'fields': ('view_count', 'share_count')
        }),
        ('Related Content', {
            'fields': ('related_articles',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
    )


@admin.register(Attraction)
class AttractionAdmin(ImportExportModelAdmin):
    list_display = ['name', 'attraction_type', 'city', 'rating', 'is_featured', 'view_count']
    list_filter = ['attraction_type', 'is_featured', 'is_active', 'city']
    search_fields = ['name', 'arabic_name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ['rating', 'review_count', 'view_count', 'created_at', 'updated_at']


@admin.register(Recipe)
class RecipeAdmin(ImportExportModelAdmin):
    list_display = ['name', 'meal_type', 'difficulty', 'prep_time', 'cook_time', 'is_featured', 'view_count']
    list_filter = ['meal_type', 'difficulty', 'is_featured', 'is_active']
    search_fields = ['name', 'arabic_name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ['rating', 'review_count', 'view_count', 'created_at', 'updated_at']


@admin.register(Event)
class EventAdmin(ImportExportModelAdmin):
    list_display = ['name', 'event_type', 'city', 'start_date', 'is_recurring', 'is_featured']
    list_filter = ['event_type', 'is_recurring', 'is_featured', 'is_active', 'city']
    search_fields = ['name', 'arabic_name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ['view_count', 'created_at', 'updated_at']
    date_hierarchy = 'start_date'


@admin.register(Accommodation)
class AccommodationAdmin(ImportExportModelAdmin):
    list_display = ['name', 'accommodation_type', 'city', 'star_rating', 'price_range', 'rating', 'is_featured']
    list_filter = ['accommodation_type', 'star_rating', 'is_featured', 'is_active', 'city']
    search_fields = ['name', 'description', 'address']
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ['rating', 'review_count', 'view_count', 'created_at', 'updated_at']


@admin.register(TravelGuide)
class TravelGuideAdmin(ImportExportModelAdmin):
    list_display = ['title', 'guide_type', 'city', 'is_featured', 'view_count', 'created_at']
    list_filter = ['guide_type', 'is_featured', 'is_active', 'city']
    search_fields = ['title', 'content', 'excerpt']
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ['view_count', 'created_at', 'updated_at']
