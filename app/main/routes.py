"""
Main routes - Public pages for Morocco World Cup website
"""
from flask import render_template, abort, request, jsonify
from sqlalchemy import desc
from models import (
    db, NewsArticle, NewsStatus, Category, Tag, Tournament, Team, City,
    Stadium, Country, Lodging, Restaurant, Hospital, Attorney,
    ClassifiedAd, ClassifiedCategory, AdStatus, WorldCup2030
)
from . import main


@main.route('/')
def index():
    """Homepage with aggregated content from all sections"""
    # Get featured/breaking news
    breaking_news = NewsArticle.query.filter_by(
        status=NewsStatus.PUBLISHED, is_breaking=True
    ).order_by(desc(NewsArticle.published_at)).limit(3).all()

    featured_news = NewsArticle.query.filter_by(
        status=NewsStatus.PUBLISHED, is_featured=True
    ).order_by(desc(NewsArticle.published_at)).limit(6).all()

    # Latest news
    latest_news = NewsArticle.query.filter_by(
        status=NewsStatus.PUBLISHED
    ).order_by(desc(NewsArticle.published_at)).limit(10).all()

    # Featured tournaments
    featured_tournaments = Tournament.query.filter_by(
        is_featured=True
    ).order_by(desc(Tournament.start_date)).limit(5).all()

    # Host cities
    host_cities = City.query.filter_by(is_host_city=True).limit(6).all()

    # Featured services
    featured_lodging = Lodging.query.filter_by(is_featured=True, is_active=True).limit(3).all()
    featured_restaurants = Restaurant.query.filter_by(is_featured=True, is_active=True).limit(3).all()

    # Recent classified ads
    recent_ads = ClassifiedAd.query.filter_by(
        status=AdStatus.APPROVED
    ).order_by(desc(ClassifiedAd.created_at)).limit(6).all()

    return render_template('main/index.html',
                         breaking_news=breaking_news,
                         featured_news=featured_news,
                         latest_news=latest_news,
                         featured_tournaments=featured_tournaments,
                         host_cities=host_cities,
                         featured_lodging=featured_lodging,
                         featured_restaurants=featured_restaurants,
                         recent_ads=recent_ads)


# ============================================================================
# NEWS ROUTES
# ============================================================================

@main.route('/news')
def news():
    """News listing page"""
    page = request.args.get('page', 1, type=int)
    category_slug = request.args.get('category')
    tag_slug = request.args.get('tag')

    query = NewsArticle.query.filter_by(status=NewsStatus.PUBLISHED)

    if category_slug:
        category = Category.query.filter_by(slug=category_slug).first_or_404()
        query = query.filter_by(category_id=category.id)

    if tag_slug:
        tag = Tag.query.filter_by(slug=tag_slug).first_or_404()
        query = query.filter(NewsArticle.tags.contains(tag))

    articles = query.order_by(desc(NewsArticle.published_at)).paginate(
        page=page, per_page=20, error_out=False
    )

    categories = Category.query.filter_by(is_active=True).order_by(Category.order).all()
    popular_tags = Tag.query.limit(20).all()

    return render_template('main/news.html',
                         articles=articles,
                         categories=categories,
                         popular_tags=popular_tags)


@main.route('/news/<slug>')
def news_detail(slug):
    """News article detail page"""
    article = NewsArticle.query.filter_by(
        slug=slug, status=NewsStatus.PUBLISHED
    ).first_or_404()

    # Increment view count
    article.increment_views()

    # Get related articles (same category or tags)
    related_articles = NewsArticle.query.filter(
        NewsArticle.id != article.id,
        NewsArticle.status == NewsStatus.PUBLISHED,
        NewsArticle.category_id == article.category_id
    ).order_by(desc(NewsArticle.published_at)).limit(5).all()

    return render_template('main/news_detail.html',
                         article=article,
                         related_articles=related_articles)


@main.route('/category/<slug>')
def category(slug):
    """News category page"""
    category = Category.query.filter_by(slug=slug, is_active=True).first_or_404()
    page = request.args.get('page', 1, type=int)

    articles = NewsArticle.query.filter_by(
        category_id=category.id, status=NewsStatus.PUBLISHED
    ).order_by(desc(NewsArticle.published_at)).paginate(
        page=page, per_page=20, error_out=False
    )

    return render_template('main/category.html', category=category, articles=articles)


# ============================================================================
# TOURNAMENT ROUTES
# ============================================================================

@main.route('/tournaments')
def tournaments():
    """Tournaments listing page"""
    upcoming = Tournament.query.filter_by(status='upcoming').order_by(Tournament.start_date).all()
    ongoing = Tournament.query.filter_by(status='ongoing').order_by(Tournament.start_date).all()
    completed = Tournament.query.filter_by(status='completed').order_by(desc(Tournament.start_date)).limit(10).all()

    return render_template('main/tournaments.html',
                         upcoming=upcoming,
                         ongoing=ongoing,
                         completed=completed)


@main.route('/tournament/<slug>')
def tournament_detail(slug):
    """Tournament detail page"""
    tournament = Tournament.query.filter_by(slug=slug).first_or_404()

    # Get teams in tournament
    teams = tournament.teams.all()

    # Get tournament news
    tournament_news = NewsArticle.query.filter_by(
        tournament_id=tournament.id, status=NewsStatus.PUBLISHED
    ).order_by(desc(NewsArticle.published_at)).limit(10).all()

    return render_template('main/tournament_detail.html',
                         tournament=tournament,
                         teams=teams,
                         tournament_news=tournament_news)


@main.route('/teams')
def teams():
    """Teams listing page"""
    teams = Team.query.order_by(Team.name).all()
    return render_template('main/teams.html', teams=teams)


@main.route('/team/<slug>')
def team_detail(slug):
    """Team detail page"""
    team = Team.query.filter_by(slug=slug).first_or_404()

    # Get team's tournaments
    tournaments = team.tournaments.all()

    # Get team's country
    country = team.country

    return render_template('main/team_detail.html',
                         team=team,
                         tournaments=tournaments,
                         country=country)


# ============================================================================
# CITY & STADIUM ROUTES
# ============================================================================

@main.route('/cities')
def cities():
    """Host cities listing page"""
    host_cities = City.query.filter_by(is_host_city=True).all()
    other_cities = City.query.filter_by(is_host_city=False).all()

    return render_template('main/cities.html',
                         host_cities=host_cities,
                         other_cities=other_cities)


@main.route('/city/<slug>')
def city_detail(slug):
    """City detail page"""
    city = City.query.filter_by(slug=slug).first_or_404()

    # Get city stadiums
    stadiums = city.stadiums.all()

    # Get city services
    lodgings = city.lodgings.filter_by(is_active=True).limit(10).all()
    restaurants = city.restaurants.filter_by(is_active=True).limit(10).all()
    hospitals = city.hospitals.filter_by(is_active=True).limit(5).all()
    attorneys = city.attorneys.filter_by(is_active=True).limit(5).all()

    return render_template('main/city_detail.html',
                         city=city,
                         stadiums=stadiums,
                         lodgings=lodgings,
                         restaurants=restaurants,
                         hospitals=hospitals,
                         attorneys=attorneys)


@main.route('/stadiums')
def stadiums():
    """Stadiums listing page"""
    worldcup_stadiums = Stadium.query.filter_by(is_worldcup_venue=True).all()
    other_stadiums = Stadium.query.filter_by(is_worldcup_venue=False).all()

    return render_template('main/stadiums.html',
                         worldcup_stadiums=worldcup_stadiums,
                         other_stadiums=other_stadiums)


@main.route('/stadium/<slug>')
def stadium_detail(slug):
    """Stadium detail page"""
    stadium = Stadium.query.filter_by(slug=slug).first_or_404()

    # Get city
    city = stadium.city

    # Get tournaments at this stadium
    tournaments = stadium.tournaments.all()

    return render_template('main/stadium_detail.html',
                         stadium=stadium,
                         city=city,
                         tournaments=tournaments)


# ============================================================================
# DIRECTORY ROUTES
# ============================================================================

@main.route('/lodging')
def lodging():
    """Lodging directory page"""
    page = request.args.get('page', 1, type=int)
    city_id = request.args.get('city', type=int)

    query = Lodging.query.filter_by(is_active=True)

    if city_id:
        query = query.filter_by(city_id=city_id)

    lodgings = query.order_by(Lodging.is_featured.desc(), Lodging.name).paginate(
        page=page, per_page=20, error_out=False
    )

    cities = City.query.order_by(City.name).all()

    return render_template('main/lodging.html', lodgings=lodgings, cities=cities)


@main.route('/lodging/<slug>')
def lodging_detail(slug):
    """Lodging detail page"""
    lodging = Lodging.query.filter_by(slug=slug, is_active=True).first_or_404()
    city = lodging.city

    # Get nearby lodgings
    nearby = Lodging.query.filter(
        Lodging.id != lodging.id,
        Lodging.city_id == city.id,
        Lodging.is_active == True
    ).limit(5).all()

    return render_template('main/lodging_detail.html',
                         lodging=lodging,
                         city=city,
                         nearby=nearby)


@main.route('/restaurants')
def restaurants():
    """Restaurants directory page"""
    page = request.args.get('page', 1, type=int)
    city_id = request.args.get('city', type=int)

    query = Restaurant.query.filter_by(is_active=True)

    if city_id:
        query = query.filter_by(city_id=city_id)

    restaurants = query.order_by(Restaurant.is_featured.desc(), Restaurant.name).paginate(
        page=page, per_page=20, error_out=False
    )

    cities = City.query.order_by(City.name).all()

    return render_template('main/restaurants.html', restaurants=restaurants, cities=cities)


@main.route('/restaurant/<slug>')
def restaurant_detail(slug):
    """Restaurant detail page"""
    restaurant = Restaurant.query.filter_by(slug=slug, is_active=True).first_or_404()
    city = restaurant.city

    # Get nearby restaurants
    nearby = Restaurant.query.filter(
        Restaurant.id != restaurant.id,
        Restaurant.city_id == city.id,
        Restaurant.is_active == True
    ).limit(5).all()

    return render_template('main/restaurant_detail.html',
                         restaurant=restaurant,
                         city=city,
                         nearby=nearby)


@main.route('/hospitals')
def hospitals():
    """Hospitals directory page"""
    city_id = request.args.get('city', type=int)

    query = Hospital.query.filter_by(is_active=True)

    if city_id:
        query = query.filter_by(city_id=city_id)

    hospitals = query.order_by(Hospital.is_24_hours.desc(), Hospital.name).all()
    cities = City.query.order_by(City.name).all()

    return render_template('main/hospitals.html', hospitals=hospitals, cities=cities)


@main.route('/hospital/<slug>')
def hospital_detail(slug):
    """Hospital detail page"""
    hospital = Hospital.query.filter_by(slug=slug, is_active=True).first_or_404()
    city = hospital.city

    return render_template('main/hospital_detail.html', hospital=hospital, city=city)


@main.route('/attorneys')
def attorneys():
    """Attorneys directory page"""
    city_id = request.args.get('city', type=int)

    query = Attorney.query.filter_by(is_active=True)

    if city_id:
        query = query.filter_by(city_id=city_id)

    attorneys = query.order_by(Attorney.name).all()
    cities = City.query.order_by(City.name).all()

    return render_template('main/attorneys.html', attorneys=attorneys, cities=cities)


@main.route('/attorney/<slug>')
def attorney_detail(slug):
    """Attorney detail page"""
    attorney = Attorney.query.filter_by(slug=slug, is_active=True).first_or_404()
    city = attorney.city

    return render_template('main/attorney_detail.html', attorney=attorney, city=city)


# ============================================================================
# CLASSIFIED ADS ROUTES
# ============================================================================

@main.route('/classifieds')
def classifieds():
    """Classified ads listing page"""
    page = request.args.get('page', 1, type=int)
    category_id = request.args.get('category', type=int)

    query = ClassifiedAd.query.filter_by(status=AdStatus.APPROVED)

    if category_id:
        query = query.filter_by(category_id=category_id)

    ads = query.order_by(ClassifiedAd.is_featured.desc(), desc(ClassifiedAd.created_at)).paginate(
        page=page, per_page=20, error_out=False
    )

    categories = ClassifiedCategory.query.filter_by(is_active=True).order_by(ClassifiedCategory.order).all()

    return render_template('main/classifieds.html', ads=ads, categories=categories)


@main.route('/classified/<int:id>')
def classified_detail(id):
    """Classified ad detail page"""
    ad = ClassifiedAd.query.filter_by(id=id, status=AdStatus.APPROVED).first_or_404()

    # Increment view count
    ad.increment_views()

    # Get related ads
    related_ads = ClassifiedAd.query.filter(
        ClassifiedAd.id != ad.id,
        ClassifiedAd.status == AdStatus.APPROVED,
        ClassifiedAd.category_id == ad.category_id
    ).order_by(desc(ClassifiedAd.created_at)).limit(5).all()

    return render_template('main/classified_detail.html', ad=ad, related_ads=related_ads)


# ============================================================================
# SPECIAL PAGES
# ============================================================================

@main.route('/worldcup-2030')
def worldcup_2030():
    """Special 2030 World Cup page"""
    wc2030 = WorldCup2030.query.filter_by(is_published=True).first()

    if not wc2030:
        abort(404)

    # Get the 2030 tournament
    tournament = Tournament.query.filter_by(is_worldcup_2030=True).first()

    # Get host cities
    host_cities = City.query.filter_by(is_host_city=True).all()

    # Get World Cup stadiums
    stadiums = Stadium.query.filter_by(is_worldcup_venue=True).all()

    # Get related news
    related_news = NewsArticle.query.filter_by(
        tournament_id=tournament.id if tournament else None,
        status=NewsStatus.PUBLISHED
    ).order_by(desc(NewsArticle.published_at)).limit(6).all()

    return render_template('main/worldcup_2030.html',
                         wc2030=wc2030,
                         tournament=tournament,
                         host_cities=host_cities,
                         stadiums=stadiums,
                         related_news=related_news)


@main.route('/about')
def about():
    """About page"""
    return render_template('main/about.html')


@main.route('/contact')
def contact():
    """Contact page"""
    return render_template('main/contact.html')
