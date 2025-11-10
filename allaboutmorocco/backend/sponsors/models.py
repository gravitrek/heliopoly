"""
Sponsor management models for AllAboutMorocco.com
"""
from django.db import models
from django.utils.text import slugify
from django.utils import timezone


class SponsorTier(models.Model):
    """Sponsorship tiers with different benefits"""

    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    description = models.TextField()

    # Pricing
    price_monthly = models.DecimalField(max_digits=10, decimal_places=2)
    price_yearly = models.DecimalField(max_digits=10, decimal_places=2)

    # Benefits
    benefits = models.JSONField(default=list)

    # Display settings
    max_logo_width = models.IntegerField(default=200)
    max_logo_height = models.IntegerField(default=100)
    can_add_description = models.BooleanField(default=True)
    can_add_links = models.BooleanField(default=True)
    featured_on_homepage = models.BooleanField(default=False)

    # Position priority (lower number = higher priority)
    priority = models.IntegerField(default=100)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['priority', 'name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Sponsor(models.Model):
    """Sponsors and advertisers"""

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('active', 'Active'),
        ('paused', 'Paused'),
        ('expired', 'Expired'),
        ('cancelled', 'Cancelled'),
    ]

    # Basic info
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    description = models.TextField(blank=True)

    # Contact
    contact_person = models.CharField(max_length=200, blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=50, blank=True)
    website = models.URLField()

    # Sponsorship details
    tier = models.ForeignKey(SponsorTier, on_delete=models.PROTECT, related_name='sponsors')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    # Dates
    start_date = models.DateField()
    end_date = models.DateField()

    # Media
    logo = models.ImageField(upload_to='sponsors/logos/')
    banner = models.ImageField(upload_to='sponsors/banners/', blank=True)

    # Links
    target_url = models.URLField(help_text='Where clicks should go')
    tracking_code = models.CharField(max_length=200, blank=True)

    # Display settings
    show_on_homepage = models.BooleanField(default=False)
    show_on_articles = models.BooleanField(default=True)
    show_on_sidebar = models.BooleanField(default=True)

    # Analytics
    impression_count = models.IntegerField(default=0)
    click_count = models.IntegerField(default=0)

    # Internal notes
    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-start_date']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    @property
    def is_active(self):
        """Check if sponsor is currently active"""
        today = timezone.now().date()
        return (
            self.status == 'active' and
            self.start_date <= today <= self.end_date
        )

    @property
    def days_remaining(self):
        """Calculate days remaining in sponsorship"""
        if not self.is_active:
            return 0
        today = timezone.now().date()
        return (self.end_date - today).days

    @property
    def ctr(self):
        """Calculate click-through rate"""
        if self.impression_count == 0:
            return 0
        return (self.click_count / self.impression_count) * 100

    def increment_impressions(self):
        """Increment impression count"""
        self.impression_count += 1
        self.save(update_fields=['impression_count'])

    def increment_clicks(self):
        """Increment click count"""
        self.click_count += 1
        self.save(update_fields=['click_count'])

    def __str__(self):
        return self.name


class SponsorPlacement(models.Model):
    """Define where sponsors appear on the site"""

    PLACEMENT_TYPES = [
        ('homepage_hero', 'Homepage Hero Banner'),
        ('homepage_sidebar', 'Homepage Sidebar'),
        ('article_top', 'Article Top Banner'),
        ('article_sidebar', 'Article Sidebar'),
        ('article_inline', 'Article Inline'),
        ('footer', 'Footer'),
        ('category_page', 'Category Page Banner'),
    ]

    sponsor = models.ForeignKey(Sponsor, on_delete=models.CASCADE, related_name='placements')
    placement_type = models.CharField(max_length=50, choices=PLACEMENT_TYPES)

    # Optional category/city targeting
    categories = models.ManyToManyField('content.Category', blank=True)
    cities = models.ManyToManyField('content.City', blank=True)

    # Position (for sorting multiple sponsors in same placement)
    order = models.IntegerField(default=0)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', '-created_at']
        unique_together = ['sponsor', 'placement_type']

    def __str__(self):
        return f"{self.sponsor.name} - {self.get_placement_type_display()}"


class SponsorshipInquiry(models.Model):
    """Sponsorship inquiries from potential sponsors"""

    STATUS_CHOICES = [
        ('new', 'New'),
        ('contacted', 'Contacted'),
        ('negotiating', 'Negotiating'),
        ('converted', 'Converted'),
        ('declined', 'Declined'),
    ]

    # Company info
    company_name = models.CharField(max_length=200)
    contact_person = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=50, blank=True)
    website = models.URLField(blank=True)

    # Inquiry details
    interested_tier = models.ForeignKey(SponsorTier, on_delete=models.SET_NULL, null=True, blank=True)
    message = models.TextField()
    budget_range = models.CharField(max_length=100, blank=True)

    # Status
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Sponsorship Inquiries'

    def __str__(self):
        return f"{self.company_name} - {self.status}"
