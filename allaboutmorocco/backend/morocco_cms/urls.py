"""
URL configuration for Morocco CMS project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.routers import DefaultRouter
from content.views import (
    CategoryViewSet, CityViewSet, ArticleViewSet,
    AttractionViewSet, RecipeViewSet, EventViewSet,
    AccommodationViewSet, TravelGuideViewSet
)
from sponsors.views import (
    SponsorTierViewSet, SponsorViewSet,
    SponsorPlacementViewSet, SponsorshipInquiryViewSet
)

# Create router for API endpoints
router = DefaultRouter()

# Content endpoints
router.register(r'categories', CategoryViewSet, basename='category')
router.register(r'cities', CityViewSet, basename='city')
router.register(r'articles', ArticleViewSet, basename='article')
router.register(r'attractions', AttractionViewSet, basename='attraction')
router.register(r'recipes', RecipeViewSet, basename='recipe')
router.register(r'events', EventViewSet, basename='event')
router.register(r'accommodations', AccommodationViewSet, basename='accommodation')
router.register(r'guides', TravelGuideViewSet, basename='travelguide')

# Sponsor endpoints
router.register(r'sponsor-tiers', SponsorTierViewSet, basename='sponsortier')
router.register(r'sponsors', SponsorViewSet, basename='sponsor')
router.register(r'sponsor-placements', SponsorPlacementViewSet, basename='sponsorplacement')
router.register(r'sponsorship-inquiries', SponsorshipInquiryViewSet, basename='sponsorshipinquiry')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api-auth/', include('rest_framework.urls')),
    path('ckeditor/', include('ckeditor_uploader.urls')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# Customize admin site
admin.site.site_header = 'All About Morocco - Administration'
admin.site.site_title = 'Morocco CMS Admin'
admin.site.index_title = 'Welcome to All About Morocco CMS'
