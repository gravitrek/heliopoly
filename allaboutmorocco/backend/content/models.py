"""
Comprehensive content models for AllAboutMorocco.com
"""
from django.db import models
from django.utils.text import slugify
from django.utils import timezone
from ckeditor.fields import RichTextField
from taggit.managers import TaggableManager


class Category(models.Model):
    """Content categories for organizing Morocco content"""
    name = models.CharField(max_length=200, unique=True)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=100, blank=True)
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='children')
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    meta_description = models.CharField(max_length=160, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = 'Categories'
        ordering = ['order', 'name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class City(models.Model):
    """Major cities and regions in Morocco"""
    name = models.CharField(max_length=200, unique=True)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    arabic_name = models.CharField(max_length=200, blank=True)
    french_name = models.CharField(max_length=200, blank=True)

    description = RichTextField()
    short_description = models.TextField(max_length=500)

    # Geographic info
    region = models.CharField(max_length=200)
    population = models.IntegerField(null=True, blank=True)
    area_km2 = models.FloatField(null=True, blank=True)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    altitude = models.IntegerField(null=True, blank=True)

    # Climate
    climate_type = models.CharField(max_length=100, blank=True)
    avg_temp_summer = models.IntegerField(null=True, blank=True)
    avg_temp_winter = models.IntegerField(null=True, blank=True)

    # Tourism
    best_time_to_visit = models.CharField(max_length=200, blank=True)
    main_attractions = models.TextField(blank=True)

    # Images
    featured_image = models.ImageField(upload_to='cities/', blank=True)
    gallery_images = models.JSONField(default=list, blank=True)

    # SEO
    meta_title = models.CharField(max_length=200, blank=True)
    meta_description = models.CharField(max_length=160, blank=True)
    meta_keywords = models.CharField(max_length=500, blank=True)

    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    view_count = models.IntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = 'Cities'
        ordering = ['name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Article(models.Model):
    """Main content articles about Morocco"""

    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
        ('archived', 'Archived'),
    ]

    # Basic info
    title = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True, blank=True)
    subtitle = models.CharField(max_length=300, blank=True)

    # Content
    excerpt = models.TextField(max_length=500)
    content = RichTextField()

    # Categorization
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='articles')
    city = models.ForeignKey(City, on_delete=models.SET_NULL, null=True, blank=True, related_name='articles')
    tags = TaggableManager()

    # Media
    featured_image = models.ImageField(upload_to='articles/', blank=True)
    featured_video_url = models.URLField(blank=True)
    gallery_images = models.JSONField(default=list, blank=True)

    # Author (simplified - can be expanded)
    author_name = models.CharField(max_length=200, default='Editorial Team')

    # SEO
    meta_title = models.CharField(max_length=200, blank=True)
    meta_description = models.CharField(max_length=160, blank=True)
    meta_keywords = models.CharField(max_length=500, blank=True)

    # Publishing
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    is_featured = models.BooleanField(default=False)
    publish_date = models.DateTimeField(default=timezone.now)

    # Analytics
    view_count = models.IntegerField(default=0)
    share_count = models.IntegerField(default=0)

    # Related content
    related_articles = models.ManyToManyField('self', blank=True, symmetrical=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-publish_date']
        indexes = [
            models.Index(fields=['slug']),
            models.Index(fields=['status', '-publish_date']),
            models.Index(fields=['category', '-publish_date']),
        ]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
            # Ensure unique slug
            original_slug = self.slug
            counter = 1
            while Article.objects.filter(slug=self.slug).exists():
                self.slug = f"{original_slug}-{counter}"
                counter += 1
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class Attraction(models.Model):
    """Tourist attractions, landmarks, and points of interest"""

    ATTRACTION_TYPES = [
        ('historical', 'Historical Site'),
        ('museum', 'Museum'),
        ('natural', 'Natural Wonder'),
        ('religious', 'Religious Site'),
        ('market', 'Market/Souk'),
        ('beach', 'Beach'),
        ('mountain', 'Mountain'),
        ('desert', 'Desert'),
        ('garden', 'Garden/Park'),
        ('architecture', 'Architectural Wonder'),
        ('unesco', 'UNESCO World Heritage'),
        ('activity', 'Activity/Experience'),
    ]

    name = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True, blank=True)
    arabic_name = models.CharField(max_length=300, blank=True)

    description = RichTextField()
    short_description = models.TextField(max_length=500)

    attraction_type = models.CharField(max_length=50, choices=ATTRACTION_TYPES)
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='attractions')

    # Location
    address = models.CharField(max_length=500, blank=True)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)

    # Visit info
    opening_hours = models.CharField(max_length=300, blank=True)
    entry_fee = models.CharField(max_length=200, blank=True)
    best_time_to_visit = models.CharField(max_length=200, blank=True)
    duration = models.CharField(max_length=100, blank=True)

    # Contact
    phone = models.CharField(max_length=50, blank=True)
    email = models.EmailField(blank=True)
    website = models.URLField(blank=True)

    # Media
    featured_image = models.ImageField(upload_to='attractions/', blank=True)
    gallery_images = models.JSONField(default=list, blank=True)

    # Ratings
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0)
    review_count = models.IntegerField(default=0)

    # SEO
    meta_title = models.CharField(max_length=200, blank=True)
    meta_description = models.CharField(max_length=160, blank=True)

    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    view_count = models.IntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Recipe(models.Model):
    """Moroccan cuisine and recipes"""

    DIFFICULTY_LEVELS = [
        ('easy', 'Easy'),
        ('medium', 'Medium'),
        ('hard', 'Hard'),
    ]

    MEAL_TYPES = [
        ('breakfast', 'Breakfast'),
        ('lunch', 'Lunch'),
        ('dinner', 'Dinner'),
        ('dessert', 'Dessert'),
        ('snack', 'Snack'),
        ('drink', 'Drink'),
    ]

    name = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True, blank=True)
    arabic_name = models.CharField(max_length=300, blank=True)

    description = models.TextField()
    history = RichTextField(blank=True)

    # Recipe details
    meal_type = models.CharField(max_length=50, choices=MEAL_TYPES)
    difficulty = models.CharField(max_length=20, choices=DIFFICULTY_LEVELS)
    prep_time = models.IntegerField(help_text='Preparation time in minutes')
    cook_time = models.IntegerField(help_text='Cooking time in minutes')
    servings = models.IntegerField()

    # Ingredients and instructions
    ingredients = models.JSONField(default=list)
    instructions = models.JSONField(default=list)

    # Nutritional info (optional)
    calories = models.IntegerField(null=True, blank=True)
    nutritional_info = models.JSONField(default=dict, blank=True)

    # Regional info
    region = models.CharField(max_length=200, blank=True)
    city = models.ForeignKey(City, on_delete=models.SET_NULL, null=True, blank=True, related_name='recipes')

    # Media
    featured_image = models.ImageField(upload_to='recipes/', blank=True)
    gallery_images = models.JSONField(default=list, blank=True)
    video_url = models.URLField(blank=True)

    # Engagement
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0)
    review_count = models.IntegerField(default=0)
    view_count = models.IntegerField(default=0)

    # SEO
    meta_title = models.CharField(max_length=200, blank=True)
    meta_description = models.CharField(max_length=160, blank=True)

    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    @property
    def total_time(self):
        return self.prep_time + self.cook_time

    def __str__(self):
        return self.name


class Event(models.Model):
    """Festivals, events, and cultural celebrations in Morocco"""

    EVENT_TYPES = [
        ('festival', 'Festival'),
        ('religious', 'Religious Event'),
        ('cultural', 'Cultural Event'),
        ('music', 'Music Event'),
        ('sports', 'Sports Event'),
        ('exhibition', 'Exhibition'),
        ('conference', 'Conference'),
    ]

    name = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True, blank=True)
    arabic_name = models.CharField(max_length=300, blank=True)

    description = RichTextField()
    short_description = models.TextField(max_length=500)

    event_type = models.CharField(max_length=50, choices=EVENT_TYPES)
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='events')

    # Date info
    is_recurring = models.BooleanField(default=False)
    recurrence_info = models.CharField(max_length=300, blank=True)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)

    # Location
    venue = models.CharField(max_length=300, blank=True)
    address = models.CharField(max_length=500, blank=True)

    # Contact
    website = models.URLField(blank=True)
    phone = models.CharField(max_length=50, blank=True)
    email = models.EmailField(blank=True)

    # Media
    featured_image = models.ImageField(upload_to='events/', blank=True)
    gallery_images = models.JSONField(default=list, blank=True)

    # SEO
    meta_title = models.CharField(max_length=200, blank=True)
    meta_description = models.CharField(max_length=160, blank=True)

    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    view_count = models.IntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['start_date']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Accommodation(models.Model):
    """Hotels, riads, and accommodation options"""

    ACCOMMODATION_TYPES = [
        ('hotel', 'Hotel'),
        ('riad', 'Riad'),
        ('hostel', 'Hostel'),
        ('guesthouse', 'Guesthouse'),
        ('resort', 'Resort'),
        ('apartment', 'Apartment'),
        ('villa', 'Villa'),
    ]

    name = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True, blank=True)

    description = RichTextField()
    short_description = models.TextField(max_length=500)

    accommodation_type = models.CharField(max_length=50, choices=ACCOMMODATION_TYPES)
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='accommodations')

    # Location
    address = models.CharField(max_length=500)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)

    # Details
    star_rating = models.IntegerField(null=True, blank=True)
    price_range = models.CharField(max_length=10, blank=True)
    amenities = models.JSONField(default=list, blank=True)

    # Contact
    phone = models.CharField(max_length=50, blank=True)
    email = models.EmailField(blank=True)
    website = models.URLField(blank=True)
    booking_url = models.URLField(blank=True)

    # Media
    featured_image = models.ImageField(upload_to='accommodations/', blank=True)
    gallery_images = models.JSONField(default=list, blank=True)

    # Ratings
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0)
    review_count = models.IntegerField(default=0)

    # SEO
    meta_title = models.CharField(max_length=200, blank=True)
    meta_description = models.CharField(max_length=160, blank=True)

    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    view_count = models.IntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class TravelGuide(models.Model):
    """Comprehensive travel guides and tips"""

    GUIDE_TYPES = [
        ('city', 'City Guide'),
        ('region', 'Region Guide'),
        ('itinerary', 'Itinerary'),
        ('tips', 'Travel Tips'),
        ('transport', 'Transportation Guide'),
        ('budget', 'Budget Guide'),
        ('safety', 'Safety Guide'),
        ('culture', 'Cultural Guide'),
    ]

    title = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True, blank=True)

    guide_type = models.CharField(max_length=50, choices=GUIDE_TYPES)
    content = RichTextField()
    excerpt = models.TextField(max_length=500)

    city = models.ForeignKey(City, on_delete=models.SET_NULL, null=True, blank=True, related_name='guides')

    # Guide details
    duration = models.CharField(max_length=100, blank=True)
    budget_estimate = models.CharField(max_length=200, blank=True)
    best_season = models.CharField(max_length=200, blank=True)

    # Media
    featured_image = models.ImageField(upload_to='guides/', blank=True)

    # SEO
    meta_title = models.CharField(max_length=200, blank=True)
    meta_description = models.CharField(max_length=160, blank=True)

    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    view_count = models.IntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
