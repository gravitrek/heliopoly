"""
Database models for Landing Page Generator
"""
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Text, Integer, String, Boolean, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship
from slugify import slugify

db = SQLAlchemy()


class LandingPageTemplate(db.Model):
    """Pre-built templates for landing pages"""
    __tablename__ = 'lpg_templates'

    id = db.Column(Integer, primary_key=True)
    name = db.Column(String(200), nullable=False)
    slug = db.Column(String(200), unique=True, nullable=False)
    description = db.Column(Text)
    thumbnail = db.Column(String(500))  # URL or path to thumbnail
    html_structure = db.Column(Text, nullable=False)  # HTML template structure
    css_styles = db.Column(Text)  # Custom CSS
    js_code = db.Column(Text)  # Custom JavaScript
    is_active = db.Column(Boolean, default=True)
    is_premium = db.Column(Boolean, default=False)
    category = db.Column(String(100))  # e.g., 'lead-capture', 'product-launch', 'webinar'
    created_at = db.Column(DateTime, default=datetime.utcnow)
    updated_at = db.Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    pages = relationship('LandingPage', back_populates='template', lazy='dynamic')

    def __repr__(self):
        return f'<LandingPageTemplate {self.name}>'

    def save(self):
        """Generate slug and save"""
        if not self.slug:
            self.slug = slugify(self.name)
        db.session.add(self)
        db.session.commit()


class LandingPage(db.Model):
    """User-created landing pages"""
    __tablename__ = 'lpg_pages'

    id = db.Column(Integer, primary_key=True)
    user_id = db.Column(Integer, ForeignKey('accounts_customuser.id'), nullable=False)
    template_id = db.Column(Integer, ForeignKey('lpg_templates.id'))

    # Page Info
    title = db.Column(String(200), nullable=False)
    slug = db.Column(String(200), unique=True, nullable=False)
    description = db.Column(Text)
    language = db.Column(String(10), default='en')  # en, fr, es, ar

    # Page Content
    html_content = db.Column(Text)  # Customized HTML
    css_content = db.Column(Text)  # Custom CSS
    js_content = db.Column(Text)  # Custom JavaScript

    # Settings
    is_published = db.Column(Boolean, default=False)
    is_active = db.Column(Boolean, default=True)
    custom_domain = db.Column(String(255))  # Optional custom domain

    # SEO
    meta_title = db.Column(String(200))
    meta_description = db.Column(String(500))
    meta_keywords = db.Column(String(500))

    # Analytics
    view_count = db.Column(Integer, default=0)
    conversion_count = db.Column(Integer, default=0)

    # Timestamps
    created_at = db.Column(DateTime, default=datetime.utcnow)
    updated_at = db.Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    published_at = db.Column(DateTime)

    # Relationships
    template = relationship('LandingPageTemplate', back_populates='pages')
    sections = relationship('PageSection', back_populates='page', lazy='dynamic', cascade='all, delete-orphan')
    forms = relationship('PageForm', back_populates='page', lazy='dynamic', cascade='all, delete-orphan')
    leads = relationship('Lead', back_populates='page', lazy='dynamic', cascade='all, delete-orphan')

    def __repr__(self):
        return f'<LandingPage {self.title}>'

    def save(self):
        """Generate slug and save"""
        if not self.slug:
            base_slug = slugify(self.title)
            slug = base_slug
            counter = 1
            while LandingPage.query.filter_by(slug=slug).first():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        db.session.add(self)
        db.session.commit()

    def publish(self):
        """Publish the page"""
        self.is_published = True
        self.published_at = datetime.utcnow()
        db.session.commit()

    def unpublish(self):
        """Unpublish the page"""
        self.is_published = False
        db.session.commit()

    def increment_views(self):
        """Increment view count"""
        self.view_count += 1
        db.session.commit()

    def increment_conversions(self):
        """Increment conversion count"""
        self.conversion_count += 1
        db.session.commit()

    @property
    def conversion_rate(self):
        """Calculate conversion rate"""
        if self.view_count == 0:
            return 0
        return (self.conversion_count / self.view_count) * 100


class PageSection(db.Model):
    """Sections within a landing page"""
    __tablename__ = 'lpg_page_sections'

    id = db.Column(Integer, primary_key=True)
    page_id = db.Column(Integer, ForeignKey('lpg_pages.id'), nullable=False)

    # Section Info
    name = db.Column(String(200), nullable=False)
    section_type = db.Column(String(50), nullable=False)  # hero, features, testimonials, cta, etc.
    order = db.Column(Integer, default=0)

    # Content
    content = db.Column(JSON)  # Flexible JSON content for different section types
    html_content = db.Column(Text)
    css_classes = db.Column(String(500))

    # Settings
    is_active = db.Column(Boolean, default=True)
    background_color = db.Column(String(20))
    background_image = db.Column(String(500))

    # Timestamps
    created_at = db.Column(DateTime, default=datetime.utcnow)
    updated_at = db.Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    page = relationship('LandingPage', back_populates='sections')

    def __repr__(self):
        return f'<PageSection {self.name}>'


class PageForm(db.Model):
    """Forms within landing pages"""
    __tablename__ = 'lpg_forms'

    id = db.Column(Integer, primary_key=True)
    page_id = db.Column(Integer, ForeignKey('lpg_pages.id'), nullable=False)
    user_id = db.Column(Integer, ForeignKey('accounts_customuser.id'), nullable=False)

    # Form Info
    name = db.Column(String(200), nullable=False)
    description = db.Column(Text)
    language = db.Column(String(10), default='en')  # en, fr, es, ar

    # Settings
    submit_button_text = db.Column(String(100), default='Submit')
    success_message = db.Column(Text)
    redirect_url = db.Column(String(500))
    notification_email = db.Column(String(200))  # Email to notify on submission

    # Styling
    button_color = db.Column(String(20), default='#007bff')
    button_text_color = db.Column(String(20), default='#ffffff')

    # Status
    is_active = db.Column(Boolean, default=True)

    # Timestamps
    created_at = db.Column(DateTime, default=datetime.utcnow)
    updated_at = db.Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    page = relationship('LandingPage', back_populates='forms')
    fields = relationship('FormField', back_populates='form', lazy='dynamic', cascade='all, delete-orphan', order_by='FormField.order')

    def __repr__(self):
        return f'<PageForm {self.name}>'


class FormField(db.Model):
    """Fields within forms"""
    __tablename__ = 'lpg_form_fields'

    id = db.Column(Integer, primary_key=True)
    form_id = db.Column(Integer, ForeignKey('lpg_forms.id'), nullable=False)

    # Field Info
    label = db.Column(String(200), nullable=False)
    field_name = db.Column(String(100), nullable=False)  # Internal field name
    field_type = db.Column(String(50), nullable=False)  # text, email, phone, textarea, select, checkbox, etc.
    placeholder = db.Column(String(200))
    default_value = db.Column(String(500))

    # Validation
    is_required = db.Column(Boolean, default=False)
    min_length = db.Column(Integer)
    max_length = db.Column(Integer)
    validation_pattern = db.Column(String(500))  # Regex pattern
    validation_message = db.Column(String(500))

    # Options for select/radio/checkbox
    options = db.Column(JSON)  # List of options

    # Settings
    order = db.Column(Integer, default=0)
    is_active = db.Column(Boolean, default=True)
    css_classes = db.Column(String(500))

    # Timestamps
    created_at = db.Column(DateTime, default=datetime.utcnow)

    # Relationships
    form = relationship('PageForm', back_populates='fields')

    def __repr__(self):
        return f'<FormField {self.label}>'


class Lead(db.Model):
    """Captured leads from landing pages"""
    __tablename__ = 'lpg_leads'

    id = db.Column(Integer, primary_key=True)
    page_id = db.Column(Integer, ForeignKey('lpg_pages.id'), nullable=False)
    form_id = db.Column(Integer, ForeignKey('lpg_forms.id'))
    user_id = db.Column(Integer, ForeignKey('accounts_customuser.id'), nullable=False)  # Page owner

    # Lead Data
    data = db.Column(JSON, nullable=False)  # All form data as JSON
    language = db.Column(String(10))  # Language preference of the lead

    # Tracking
    ip_address = db.Column(String(50))
    user_agent = db.Column(String(500))
    referrer = db.Column(String(500))

    # Status
    is_read = db.Column(Boolean, default=False)
    is_starred = db.Column(Boolean, default=False)
    status = db.Column(String(50), default='new')  # new, contacted, qualified, converted, lost
    notes = db.Column(Text)

    # Timestamps
    created_at = db.Column(DateTime, default=datetime.utcnow)
    updated_at = db.Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    page = relationship('LandingPage', back_populates='leads')

    def __repr__(self):
        return f'<Lead {self.id}>'

    def mark_as_read(self):
        """Mark lead as read"""
        self.is_read = True
        db.session.commit()

    def toggle_star(self):
        """Toggle starred status"""
        self.is_starred = not self.is_starred
        db.session.commit()


class PageImage(db.Model):
    """Images uploaded for pages"""
    __tablename__ = 'lpg_images'

    id = db.Column(Integer, primary_key=True)
    user_id = db.Column(Integer, ForeignKey('accounts_customuser.id'), nullable=False)

    # Image Info
    filename = db.Column(String(500), nullable=False)
    original_filename = db.Column(String(500))
    file_path = db.Column(String(500), nullable=False)
    file_size = db.Column(Integer)  # Size in bytes
    mime_type = db.Column(String(100))
    alt_text = db.Column(String(500))

    # Dimensions
    width = db.Column(Integer)
    height = db.Column(Integer)

    # Timestamps
    created_at = db.Column(DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<PageImage {self.filename}>'


class Translation(db.Model):
    """Store translations for dynamic content"""
    __tablename__ = 'lpg_translations'

    id = db.Column(Integer, primary_key=True)

    # Translation Info
    content_type = db.Column(String(50), nullable=False)  # page, section, form, field
    content_id = db.Column(Integer, nullable=False)
    field_name = db.Column(String(100), nullable=False)  # Which field is translated

    # Languages
    language = db.Column(String(10), nullable=False)  # en, fr, es, ar
    translated_text = db.Column(Text, nullable=False)

    # Status
    is_auto_translated = db.Column(Boolean, default=False)
    is_verified = db.Column(Boolean, default=False)

    # Timestamps
    created_at = db.Column(DateTime, default=datetime.utcnow)
    updated_at = db.Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Unique constraint: one translation per content/field/language combo
    __table_args__ = (
        db.UniqueConstraint('content_type', 'content_id', 'field_name', 'language',
                          name='unique_translation'),
    )

    def __repr__(self):
        return f'<Translation {self.content_type}:{self.content_id} {self.language}>'
