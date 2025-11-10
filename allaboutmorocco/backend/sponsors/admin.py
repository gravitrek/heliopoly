"""
Admin configuration for sponsor models
"""
from django.contrib import admin
from django.utils.html import format_html
from django.utils import timezone
from .models import SponsorTier, Sponsor, SponsorPlacement, SponsorshipInquiry


@admin.register(SponsorTier)
class SponsorTierAdmin(admin.ModelAdmin):
    list_display = ['name', 'price_monthly', 'price_yearly', 'priority', 'is_active']
    list_filter = ['is_active', 'featured_on_homepage']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    ordering = ['priority', 'name']


@admin.register(Sponsor)
class SponsorAdmin(admin.ModelAdmin):
    list_display = [
        'name', 'tier', 'status', 'logo_preview',
        'start_date', 'end_date', 'days_left',
        'impression_count', 'click_count', 'ctr_display'
    ]
    list_filter = ['status', 'tier', 'show_on_homepage', 'start_date']
    search_fields = ['name', 'description', 'contact_person', 'email']
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ['impression_count', 'click_count', 'ctr_display', 'created_at', 'updated_at']
    date_hierarchy = 'start_date'

    fieldsets = (
        ('Basic Info', {
            'fields': ('name', 'slug', 'description')
        }),
        ('Contact', {
            'fields': ('contact_person', 'email', 'phone', 'website')
        }),
        ('Sponsorship Details', {
            'fields': ('tier', 'status', 'start_date', 'end_date')
        }),
        ('Media', {
            'fields': ('logo', 'banner')
        }),
        ('Links & Tracking', {
            'fields': ('target_url', 'tracking_code')
        }),
        ('Display Settings', {
            'fields': ('show_on_homepage', 'show_on_articles', 'show_on_sidebar')
        }),
        ('Analytics', {
            'fields': ('impression_count', 'click_count', 'ctr_display')
        }),
        ('Internal', {
            'fields': ('notes', 'created_at', 'updated_at')
        }),
    )

    def logo_preview(self, obj):
        if obj.logo:
            return format_html('<img src="{}" style="max-height: 50px;"/>', obj.logo.url)
        return '-'
    logo_preview.short_description = 'Logo'

    def days_left(self, obj):
        days = obj.days_remaining
        if days > 30:
            color = 'green'
        elif days > 7:
            color = 'orange'
        else:
            color = 'red'
        return format_html('<span style="color: {};">{} days</span>', color, days)
    days_left.short_description = 'Days Remaining'

    def ctr_display(self, obj):
        return f'{obj.ctr:.2f}%'
    ctr_display.short_description = 'CTR'


@admin.register(SponsorPlacement)
class SponsorPlacementAdmin(admin.ModelAdmin):
    list_display = ['sponsor', 'placement_type', 'order', 'is_active', 'created_at']
    list_filter = ['placement_type', 'is_active', 'sponsor__status']
    search_fields = ['sponsor__name']
    filter_horizontal = ['categories', 'cities']
    ordering = ['order', '-created_at']


@admin.register(SponsorshipInquiry)
class SponsorshipInquiryAdmin(admin.ModelAdmin):
    list_display = ['company_name', 'contact_person', 'email', 'interested_tier', 'status', 'created_at']
    list_filter = ['status', 'interested_tier', 'created_at']
    search_fields = ['company_name', 'contact_person', 'email', 'message']
    readonly_fields = ['created_at', 'updated_at']

    fieldsets = (
        ('Company Info', {
            'fields': ('company_name', 'contact_person', 'email', 'phone', 'website')
        }),
        ('Inquiry Details', {
            'fields': ('interested_tier', 'message', 'budget_range')
        }),
        ('Status', {
            'fields': ('status', 'notes')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
    )
