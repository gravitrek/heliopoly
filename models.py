"""
Database models for Morocco World Cup News Website
"""
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Text, Integer, String, Boolean, DateTime, ForeignKey, JSON, Float, Enum, Table
from sqlalchemy.orm import relationship
from slugify import slugify
from werkzeug.security import generate_password_hash, check_password_hash
import enum

db = SQLAlchemy()

# Association Tables
tournament_teams = Table('tournament_teams',
    db.Model.metadata,
    db.Column('tournament_id', Integer, ForeignKey('tournaments.id'), primary_key=True),
    db.Column('team_id', Integer, ForeignKey('teams.id'), primary_key=True),
    db.Column('qualified_date', DateTime),
    db.Column('status', String(50), default='qualified'),  # qualified, eliminated, champion
    db.Column('created_at', DateTime, default=datetime.utcnow)
)

article_tags = Table('article_tags',
    db.Model.metadata,
    db.Column('article_id', Integer, ForeignKey('news_articles.id'), primary_key=True),
    db.Column('tag_id', Integer, ForeignKey('tags.id'), primary_key=True)
)

# Enums
class UserRole(enum.Enum):
    ADMIN = 'admin'
    SPONSOR = 'sponsor'
    USER = 'user'
    EDITOR = 'editor'

class AdStatus(enum.Enum):
    PENDING = 'pending'
    APPROVED = 'approved'
    REJECTED = 'rejected'
    EXPIRED = 'expired'

class NewsStatus(enum.Enum):
    DRAFT = 'draft'
    PUBLISHED = 'published'
    ARCHIVED = 'archived'


# ============================================================================
# USER MANAGEMENT MODELS
# ============================================================================

class User(db.Model):
    """User model with roles and permissions"""
    __tablename__ = 'users'

    id = db.Column(Integer, primary_key=True)
    username = db.Column(String(80), unique=True, nullable=False)
    email = db.Column(String(120), unique=True, nullable=False)
    password_hash = db.Column(String(255), nullable=False)
    first_name = db.Column(String(100))
    last_name = db.Column(String(100))
    role = db.Column(Enum(UserRole), default=UserRole.USER, nullable=False)

    # Profile
    phone = db.Column(String(20))
    company = db.Column(String(200))  # For sponsors
    bio = db.Column(Text)
    avatar = db.Column(String(500))

    # Status
    is_active = db.Column(Boolean, default=True)
    is_verified = db.Column(Boolean, default=False)
    email_verified = db.Column(Boolean, default=False)

    # Timestamps
    created_at = db.Column(DateTime, default=datetime.utcnow)
    updated_at = db.Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_login = db.Column(DateTime)

    # Relationships
    articles = relationship('NewsArticle', back_populates='author', lazy='dynamic')
    classifieds = relationship('ClassifiedAd', back_populates='user', lazy='dynamic')

    def set_password(self, password):
        """Hash and set password"""
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        """Check password against hash"""
        return check_password_hash(self.password_hash, password)

    def has_role(self, role):
        """Check if user has specific role"""
        if isinstance(role, str):
            return self.role.value == role
        return self.role == role

    def is_admin(self):
        """Check if user is admin"""
        return self.role == UserRole.ADMIN

    def __repr__(self):
        return f'<User {self.username}>'


# ============================================================================
# GEOGRAPHIC & VENUE MODELS
# ============================================================================

class Country(db.Model):
    """Country model"""
    __tablename__ = 'countries'

    id = db.Column(Integer, primary_key=True)
    name = db.Column(String(100), nullable=False, unique=True)
    name_ar = db.Column(String(100))  # Arabic name
    name_fr = db.Column(String(100))  # French name
    code = db.Column(String(3), unique=True)  # ISO 3166-1 alpha-3
    flag_image = db.Column(String(500))

    # Info
    continent = db.Column(String(50))
    population = db.Column(Integer)
    capital = db.Column(String(100))
    description = db.Column(Text)

    # Football specific
    fifa_ranking = db.Column(Integer)
    confederation = db.Column(String(50))  # CAF, UEFA, CONMEBOL, etc.

    # Timestamps
    created_at = db.Column(DateTime, default=datetime.utcnow)
    updated_at = db.Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    cities = relationship('City', back_populates='country', lazy='dynamic')
    teams = relationship('Team', back_populates='country', lazy='dynamic')

    def __repr__(self):
        return f'<Country {self.name}>'


class City(db.Model):
    """City model - especially for host cities"""
    __tablename__ = 'cities'

    id = db.Column(Integer, primary_key=True)
    name = db.Column(String(100), nullable=False)
    name_ar = db.Column(String(100))
    name_fr = db.Column(String(100))
    slug = db.Column(String(120), unique=True, nullable=False)
    country_id = db.Column(Integer, ForeignKey('countries.id'), nullable=False)

    # Info
    description = db.Column(Text)
    population = db.Column(Integer)
    area = db.Column(Float)  # in square km
    timezone = db.Column(String(50))
    coordinates = db.Column(String(100))  # lat,long

    # Images
    image = db.Column(String(500))
    banner_image = db.Column(String(500))

    # Host city info
    is_host_city = db.Column(Boolean, default=False)
    host_city_info = db.Column(Text)  # Special info for host cities

    # Tourism
    attractions = db.Column(JSON)  # List of attractions
    transport_info = db.Column(Text)

    # Timestamps
    created_at = db.Column(DateTime, default=datetime.utcnow)
    updated_at = db.Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    country = relationship('Country', back_populates='cities')
    stadiums = relationship('Stadium', back_populates='city', lazy='dynamic')
    lodgings = relationship('Lodging', back_populates='city', lazy='dynamic')
    restaurants = relationship('Restaurant', back_populates='city', lazy='dynamic')
    hospitals = relationship('Hospital', back_populates='city', lazy='dynamic')
    attorneys = relationship('Attorney', back_populates='city', lazy='dynamic')

    def save(self):
        """Generate slug and save"""
        if not self.slug:
            self.slug = slugify(self.name)
        db.session.add(self)
        db.session.commit()

    def __repr__(self):
        return f'<City {self.name}>'


class Stadium(db.Model):
    """Stadium model"""
    __tablename__ = 'stadiums'

    id = db.Column(Integer, primary_key=True)
    name = db.Column(String(200), nullable=False)
    name_ar = db.Column(String(200))
    name_fr = db.Column(String(200))
    slug = db.Column(String(220), unique=True, nullable=False)
    city_id = db.Column(Integer, ForeignKey('cities.id'), nullable=False)

    # Info
    capacity = db.Column(Integer)
    opened_year = db.Column(Integer)
    description = db.Column(Text)
    address = db.Column(String(500))
    coordinates = db.Column(String(100))

    # Images
    image = db.Column(String(500))
    gallery = db.Column(JSON)  # Array of image URLs

    # Features
    facilities = db.Column(JSON)  # List of facilities
    accessibility = db.Column(Text)

    # World Cup specific
    is_worldcup_venue = db.Column(Boolean, default=False)
    renovation_info = db.Column(Text)

    # Timestamps
    created_at = db.Column(DateTime, default=datetime.utcnow)
    updated_at = db.Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    city = relationship('City', back_populates='stadiums')
    tournaments = relationship('Tournament', back_populates='main_stadium', lazy='dynamic')

    def save(self):
        """Generate slug and save"""
        if not self.slug:
            self.slug = slugify(self.name)
        db.session.add(self)
        db.session.commit()

    def __repr__(self):
        return f'<Stadium {self.name}>'


# ============================================================================
# TOURNAMENT & TEAM MODELS
# ============================================================================

class Tournament(db.Model):
    """Tournament model"""
    __tablename__ = 'tournaments'

    id = db.Column(Integer, primary_key=True)
    name = db.Column(String(200), nullable=False)
    name_ar = db.Column(String(200))
    name_fr = db.Column(String(200))
    slug = db.Column(String(220), unique=True, nullable=False)

    # Info
    year = db.Column(Integer, nullable=False)
    description = db.Column(Text)
    tournament_type = db.Column(String(100))  # World Cup, African Cup, Friendly, etc.

    # Dates
    start_date = db.Column(DateTime)
    end_date = db.Column(DateTime)

    # Venue
    main_stadium_id = db.Column(Integer, ForeignKey('stadiums.id'))
    host_cities = db.Column(JSON)  # Array of city IDs

    # Status
    status = db.Column(String(50), default='upcoming')  # upcoming, ongoing, completed

    # Info
    logo = db.Column(String(500))
    banner = db.Column(String(500))
    official_website = db.Column(String(500))

    # Special flags
    is_featured = db.Column(Boolean, default=False)
    is_worldcup_2030 = db.Column(Boolean, default=False)

    # Timestamps
    created_at = db.Column(DateTime, default=datetime.utcnow)
    updated_at = db.Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    main_stadium = relationship('Stadium', back_populates='tournaments')
    teams = relationship('Team', secondary=tournament_teams, back_populates='tournaments')
    articles = relationship('NewsArticle', back_populates='tournament', lazy='dynamic')
    rosters = relationship('Roster', back_populates='tournament', lazy='dynamic')

    def save(self):
        """Generate slug and save"""
        if not self.slug:
            self.slug = slugify(f"{self.name} {self.year}")
        db.session.add(self)
        db.session.commit()

    def __repr__(self):
        return f'<Tournament {self.name} {self.year}>'


class Team(db.Model):
    """Team/National Team model"""
    __tablename__ = 'teams'

    id = db.Column(Integer, primary_key=True)
    name = db.Column(String(200), nullable=False)
    name_ar = db.Column(String(200))
    name_fr = db.Column(String(200))
    slug = db.Column(String(220), unique=True, nullable=False)
    country_id = db.Column(Integer, ForeignKey('countries.id'), nullable=False)

    # Info
    nickname = db.Column(String(200))
    founded = db.Column(Integer)
    description = db.Column(Text)

    # Images
    logo = db.Column(String(500))
    team_photo = db.Column(String(500))

    # Stats
    fifa_ranking = db.Column(Integer)
    confederation = db.Column(String(50))

    # Timestamps
    created_at = db.Column(DateTime, default=datetime.utcnow)
    updated_at = db.Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    country = relationship('Country', back_populates='teams')
    tournaments = relationship('Tournament', secondary=tournament_teams, back_populates='teams')
    rosters = relationship('Roster', back_populates='team', lazy='dynamic')

    def save(self):
        """Generate slug and save"""
        if not self.slug:
            self.slug = slugify(self.name)
        db.session.add(self)
        db.session.commit()

    def __repr__(self):
        return f'<Team {self.name}>'


class Roster(db.Model):
    """Player roster for specific tournaments"""
    __tablename__ = 'rosters'

    id = db.Column(Integer, primary_key=True)
    team_id = db.Column(Integer, ForeignKey('teams.id'), nullable=False)
    tournament_id = db.Column(Integer, ForeignKey('tournaments.id'), nullable=False)

    # Player info
    player_name = db.Column(String(200), nullable=False)
    player_name_ar = db.Column(String(200))
    player_name_fr = db.Column(String(200))
    jersey_number = db.Column(Integer)
    position = db.Column(String(50))  # Goalkeeper, Defender, Midfielder, Forward

    # Details
    date_of_birth = db.Column(DateTime)
    club_team = db.Column(String(200))
    photo = db.Column(String(500))

    # Stats
    caps = db.Column(Integer, default=0)  # International appearances
    goals = db.Column(Integer, default=0)

    # Timestamps
    created_at = db.Column(DateTime, default=datetime.utcnow)
    updated_at = db.Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    team = relationship('Team', back_populates='rosters')
    tournament = relationship('Tournament', back_populates='rosters')

    def __repr__(self):
        return f'<Roster {self.player_name} - {self.team_id}>'


# ============================================================================
# NEWS & CONTENT MODELS
# ============================================================================

class Category(db.Model):
    """News category model"""
    __tablename__ = 'categories'

    id = db.Column(Integer, primary_key=True)
    name = db.Column(String(100), nullable=False, unique=True)
    name_ar = db.Column(String(100))
    name_fr = db.Column(String(100))
    slug = db.Column(String(120), unique=True, nullable=False)
    description = db.Column(Text)
    icon = db.Column(String(100))
    color = db.Column(String(20))

    # Order
    order = db.Column(Integer, default=0)
    is_active = db.Column(Boolean, default=True)

    # Timestamps
    created_at = db.Column(DateTime, default=datetime.utcnow)

    # Relationships
    articles = relationship('NewsArticle', back_populates='category', lazy='dynamic')

    def save(self):
        """Generate slug and save"""
        if not self.slug:
            self.slug = slugify(self.name)
        db.session.add(self)
        db.session.commit()

    def __repr__(self):
        return f'<Category {self.name}>'


class Tag(db.Model):
    """Tag model for articles"""
    __tablename__ = 'tags'

    id = db.Column(Integer, primary_key=True)
    name = db.Column(String(50), nullable=False, unique=True)
    slug = db.Column(String(60), unique=True, nullable=False)

    # Timestamps
    created_at = db.Column(DateTime, default=datetime.utcnow)

    # Relationships
    articles = relationship('NewsArticle', secondary=article_tags, back_populates='tags')

    def save(self):
        """Generate slug and save"""
        if not self.slug:
            self.slug = slugify(self.name)
        db.session.add(self)
        db.session.commit()

    def __repr__(self):
        return f'<Tag {self.name}>'


class NewsArticle(db.Model):
    """News article model"""
    __tablename__ = 'news_articles'

    id = db.Column(Integer, primary_key=True)
    author_id = db.Column(Integer, ForeignKey('users.id'), nullable=False)
    category_id = db.Column(Integer, ForeignKey('categories.id'))
    tournament_id = db.Column(Integer, ForeignKey('tournaments.id'))

    # Content
    title = db.Column(String(500), nullable=False)
    title_ar = db.Column(String(500))
    title_fr = db.Column(String(500))
    slug = db.Column(String(520), unique=True, nullable=False)

    summary = db.Column(Text)
    summary_ar = db.Column(Text)
    summary_fr = db.Column(Text)

    content = db.Column(Text, nullable=False)
    content_ar = db.Column(Text)
    content_fr = db.Column(Text)

    # Media
    featured_image = db.Column(String(500))
    gallery = db.Column(JSON)  # Array of image URLs
    video_url = db.Column(String(500))

    # SEO
    meta_description = db.Column(String(500))
    meta_keywords = db.Column(String(500))

    # Status
    status = db.Column(Enum(NewsStatus), default=NewsStatus.DRAFT, nullable=False)
    is_featured = db.Column(Boolean, default=False)
    is_breaking = db.Column(Boolean, default=False)

    # Engagement
    view_count = db.Column(Integer, default=0)

    # Publishing
    published_at = db.Column(DateTime)

    # Timestamps
    created_at = db.Column(DateTime, default=datetime.utcnow)
    updated_at = db.Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    author = relationship('User', back_populates='articles')
    category = relationship('Category', back_populates='articles')
    tournament = relationship('Tournament', back_populates='articles')
    tags = relationship('Tag', secondary=article_tags, back_populates='articles')

    def save(self):
        """Generate slug and save"""
        if not self.slug:
            base_slug = slugify(self.title)
            slug = base_slug
            counter = 1
            while NewsArticle.query.filter_by(slug=slug).first():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        db.session.add(self)
        db.session.commit()

    def publish(self):
        """Publish article"""
        self.status = NewsStatus.PUBLISHED
        if not self.published_at:
            self.published_at = datetime.utcnow()
        db.session.commit()

    def increment_views(self):
        """Increment view count"""
        self.view_count += 1
        db.session.commit()

    def __repr__(self):
        return f'<NewsArticle {self.title}>'


# ============================================================================
# DIRECTORY MODELS
# ============================================================================

class Lodging(db.Model):
    """Lodging/Hotel directory"""
    __tablename__ = 'lodgings'

    id = db.Column(Integer, primary_key=True)
    city_id = db.Column(Integer, ForeignKey('cities.id'), nullable=False)

    # Info
    name = db.Column(String(200), nullable=False)
    name_ar = db.Column(String(200))
    name_fr = db.Column(String(200))
    slug = db.Column(String(220), unique=True, nullable=False)

    type = db.Column(String(50))  # Hotel, Hostel, Apartment, Guest House
    description = db.Column(Text)

    # Contact
    address = db.Column(String(500))
    phone = db.Column(String(50))
    email = db.Column(String(120))
    website = db.Column(String(500))
    coordinates = db.Column(String(100))

    # Details
    star_rating = db.Column(Integer)  # 1-5 stars
    price_range = db.Column(String(50))  # $, $$, $$$, $$$$
    amenities = db.Column(JSON)  # List of amenities

    # Images
    image = db.Column(String(500))
    gallery = db.Column(JSON)

    # Status
    is_active = db.Column(Boolean, default=True)
    is_verified = db.Column(Boolean, default=False)
    is_featured = db.Column(Boolean, default=False)

    # Timestamps
    created_at = db.Column(DateTime, default=datetime.utcnow)
    updated_at = db.Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    city = relationship('City', back_populates='lodgings')

    def save(self):
        """Generate slug and save"""
        if not self.slug:
            self.slug = slugify(self.name)
        db.session.add(self)
        db.session.commit()

    def __repr__(self):
        return f'<Lodging {self.name}>'


class Restaurant(db.Model):
    """Restaurant directory"""
    __tablename__ = 'restaurants'

    id = db.Column(Integer, primary_key=True)
    city_id = db.Column(Integer, ForeignKey('cities.id'), nullable=False)

    # Info
    name = db.Column(String(200), nullable=False)
    name_ar = db.Column(String(200))
    name_fr = db.Column(String(200))
    slug = db.Column(String(220), unique=True, nullable=False)

    cuisine_type = db.Column(String(100))  # Moroccan, Italian, etc.
    description = db.Column(Text)

    # Contact
    address = db.Column(String(500))
    phone = db.Column(String(50))
    email = db.Column(String(120))
    website = db.Column(String(500))
    coordinates = db.Column(String(100))

    # Details
    price_range = db.Column(String(50))
    specialties = db.Column(JSON)
    hours = db.Column(JSON)  # Operating hours

    # Images
    image = db.Column(String(500))
    gallery = db.Column(JSON)

    # Status
    is_active = db.Column(Boolean, default=True)
    is_verified = db.Column(Boolean, default=False)
    is_featured = db.Column(Boolean, default=False)

    # Timestamps
    created_at = db.Column(DateTime, default=datetime.utcnow)
    updated_at = db.Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    city = relationship('City', back_populates='restaurants')

    def save(self):
        """Generate slug and save"""
        if not self.slug:
            self.slug = slugify(self.name)
        db.session.add(self)
        db.session.commit()

    def __repr__(self):
        return f'<Restaurant {self.name}>'


class Hospital(db.Model):
    """Hospital/Medical facility directory"""
    __tablename__ = 'hospitals'

    id = db.Column(Integer, primary_key=True)
    city_id = db.Column(Integer, ForeignKey('cities.id'), nullable=False)

    # Info
    name = db.Column(String(200), nullable=False)
    name_ar = db.Column(String(200))
    name_fr = db.Column(String(200))
    slug = db.Column(String(220), unique=True, nullable=False)

    type = db.Column(String(100))  # Hospital, Clinic, Emergency Center
    description = db.Column(Text)

    # Contact
    address = db.Column(String(500))
    phone = db.Column(String(50))
    emergency_phone = db.Column(String(50))
    email = db.Column(String(120))
    website = db.Column(String(500))
    coordinates = db.Column(String(100))

    # Details
    services = db.Column(JSON)  # List of services
    specializations = db.Column(JSON)
    languages_spoken = db.Column(JSON)
    hours = db.Column(JSON)

    # Images
    image = db.Column(String(500))

    # Status
    is_active = db.Column(Boolean, default=True)
    is_verified = db.Column(Boolean, default=False)
    is_24_hours = db.Column(Boolean, default=False)

    # Timestamps
    created_at = db.Column(DateTime, default=datetime.utcnow)
    updated_at = db.Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    city = relationship('City', back_populates='hospitals')

    def save(self):
        """Generate slug and save"""
        if not self.slug:
            self.slug = slugify(self.name)
        db.session.add(self)
        db.session.commit()

    def __repr__(self):
        return f'<Hospital {self.name}>'


class Attorney(db.Model):
    """Attorney/Legal services directory"""
    __tablename__ = 'attorneys'

    id = db.Column(Integer, primary_key=True)
    city_id = db.Column(Integer, ForeignKey('cities.id'), nullable=False)

    # Info
    name = db.Column(String(200), nullable=False)
    name_ar = db.Column(String(200))
    name_fr = db.Column(String(200))
    slug = db.Column(String(220), unique=True, nullable=False)

    firm_name = db.Column(String(200))
    description = db.Column(Text)

    # Contact
    address = db.Column(String(500))
    phone = db.Column(String(50))
    email = db.Column(String(120))
    website = db.Column(String(500))
    coordinates = db.Column(String(100))

    # Details
    specializations = db.Column(JSON)  # Types of law practiced
    languages = db.Column(JSON)
    years_experience = db.Column(Integer)
    education = db.Column(Text)

    # Images
    photo = db.Column(String(500))

    # Status
    is_active = db.Column(Boolean, default=True)
    is_verified = db.Column(Boolean, default=False)

    # Timestamps
    created_at = db.Column(DateTime, default=datetime.utcnow)
    updated_at = db.Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    city = relationship('City', back_populates='attorneys')

    def save(self):
        """Generate slug and save"""
        if not self.slug:
            self.slug = slugify(self.name)
        db.session.add(self)
        db.session.commit()

    def __repr__(self):
        return f'<Attorney {self.name}>'


# ============================================================================
# CLASSIFIED ADS MODELS
# ============================================================================

class ClassifiedCategory(db.Model):
    """Classified ad categories"""
    __tablename__ = 'classified_categories'

    id = db.Column(Integer, primary_key=True)
    name = db.Column(String(100), nullable=False, unique=True)
    name_ar = db.Column(String(100))
    name_fr = db.Column(String(100))
    slug = db.Column(String(120), unique=True, nullable=False)
    description = db.Column(Text)
    icon = db.Column(String(100))

    # Order
    order = db.Column(Integer, default=0)
    is_active = db.Column(Boolean, default=True)

    # Timestamps
    created_at = db.Column(DateTime, default=datetime.utcnow)

    # Relationships
    ads = relationship('ClassifiedAd', back_populates='category', lazy='dynamic')

    def save(self):
        """Generate slug and save"""
        if not self.slug:
            self.slug = slugify(self.name)
        db.session.add(self)
        db.session.commit()

    def __repr__(self):
        return f'<ClassifiedCategory {self.name}>'


class ClassifiedAd(db.Model):
    """Classified advertisement model"""
    __tablename__ = 'classified_ads'

    id = db.Column(Integer, primary_key=True)
    user_id = db.Column(Integer, ForeignKey('users.id'), nullable=False)
    category_id = db.Column(Integer, ForeignKey('classified_categories.id'), nullable=False)

    # Content
    title = db.Column(String(200), nullable=False)
    description = db.Column(Text, nullable=False)

    # Details
    price = db.Column(Float)
    currency = db.Column(String(10), default='MAD')
    location = db.Column(String(200))

    # Contact
    contact_name = db.Column(String(200))
    contact_phone = db.Column(String(50))
    contact_email = db.Column(String(120))

    # Images
    images = db.Column(JSON)  # Array of image URLs

    # Status
    status = db.Column(Enum(AdStatus), default=AdStatus.PENDING, nullable=False)
    is_featured = db.Column(Boolean, default=False)

    # Dates
    expires_at = db.Column(DateTime)

    # Engagement
    view_count = db.Column(Integer, default=0)

    # Timestamps
    created_at = db.Column(DateTime, default=datetime.utcnow)
    updated_at = db.Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    user = relationship('User', back_populates='classifieds')
    category = relationship('ClassifiedCategory', back_populates='ads')

    def increment_views(self):
        """Increment view count"""
        self.view_count += 1
        db.session.commit()

    def approve(self):
        """Approve ad"""
        self.status = AdStatus.APPROVED
        db.session.commit()

    def reject(self):
        """Reject ad"""
        self.status = AdStatus.REJECTED
        db.session.commit()

    def __repr__(self):
        return f'<ClassifiedAd {self.title}>'


# ============================================================================
# SPECIAL 2030 WORLD CUP MODEL
# ============================================================================

class WorldCup2030(db.Model):
    """Special static content for 2030 World Cup"""
    __tablename__ = 'worldcup_2030'

    id = db.Column(Integer, primary_key=True)

    # Content
    title = db.Column(String(200), default='Morocco World Cup 2030')
    title_ar = db.Column(String(200))
    title_fr = db.Column(String(200))

    description = db.Column(Text)
    description_ar = db.Column(Text)
    description_fr = db.Column(Text)

    # Dates
    start_date = db.Column(DateTime)
    end_date = db.Column(DateTime)

    # Media
    hero_image = db.Column(String(500))
    logo = db.Column(String(500))
    video_url = db.Column(String(500))
    gallery = db.Column(JSON)

    # Info
    host_countries = db.Column(JSON)  # Array of country info
    host_cities_info = db.Column(JSON)  # Special info about host cities
    stadiums_info = db.Column(JSON)  # Stadium information
    qualified_teams = db.Column(JSON)  # Teams qualified so far

    # Special sections
    about_morocco = db.Column(Text)
    tourism_info = db.Column(Text)
    tickets_info = db.Column(Text)
    schedule_info = db.Column(JSON)

    # Status
    is_published = db.Column(Boolean, default=True)

    # Timestamps
    created_at = db.Column(DateTime, default=datetime.utcnow)
    updated_at = db.Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f'<WorldCup2030>'
