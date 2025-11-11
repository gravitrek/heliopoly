"""
Initialize database with sample data for Morocco World Cup website
"""
from datetime import datetime, timedelta
from app import create_app
from models import (
    db, User, UserRole, Country, City, Stadium, Tournament, Team, Roster,
    Category, Tag, NewsArticle, NewsStatus, Lodging, Restaurant, Hospital,
    Attorney, ClassifiedCategory, ClassifiedAd, AdStatus, WorldCup2030
)

def init_database():
    """Initialize database with sample data"""
    app = create_app('development')

    with app.app_context():
        # Drop all tables and recreate
        print("Dropping all tables...")
        db.drop_all()

        print("Creating all tables...")
        db.create_all()

        print("Creating sample data...")

        # ============================================================================
        # USERS
        # ============================================================================
        print("Creating users...")
        admin = User(
            username='admin',
            email='admin@moroccoworldcup.com',
            first_name='Admin',
            last_name='User',
            role=UserRole.ADMIN,
            is_active=True,
            is_verified=True
        )
        admin.set_password('admin123')

        editor = User(
            username='editor',
            email='editor@moroccoworldcup.com',
            first_name='Editor',
            last_name='User',
            role=UserRole.EDITOR,
            is_active=True,
            is_verified=True
        )
        editor.set_password('editor123')

        sponsor = User(
            username='sponsor',
            email='sponsor@moroccoworldcup.com',
            first_name='Sponsor',
            last_name='User',
            role=UserRole.SPONSOR,
            company='FIFA Sponsor Ltd',
            is_active=True,
            is_verified=True
        )
        sponsor.set_password('sponsor123')

        db.session.add_all([admin, editor, sponsor])
        db.session.commit()

        # ============================================================================
        # COUNTRIES
        # ============================================================================
        print("Creating countries...")
        morocco = Country(
            name='Morocco',
            name_ar='المغرب',
            name_fr='Maroc',
            code='MAR',
            continent='Africa',
            population=37000000,
            capital='Rabat',
            description='Morocco is a North African country with a rich history and culture.',
            fifa_ranking=13,
            confederation='CAF'
        )

        spain = Country(
            name='Spain',
            name_ar='إسبانيا',
            name_fr='Espagne',
            code='ESP',
            continent='Europe',
            capital='Madrid',
            fifa_ranking=8,
            confederation='UEFA'
        )

        portugal = Country(
            name='Portugal',
            name_ar='البرتغال',
            name_fr='Portugal',
            code='POR',
            continent='Europe',
            capital='Lisbon',
            fifa_ranking=6,
            confederation='UEFA'
        )

        # Add more countries
        brazil = Country(name='Brazil', code='BRA', confederation='CONMEBOL', fifa_ranking=5)
        argentina = Country(name='Argentina', code='ARG', confederation='CONMEBOL', fifa_ranking=1)
        france = Country(name='France', code='FRA', confederation='UEFA', fifa_ranking=2)
        germany = Country(name='Germany', code='GER', confederation='UEFA', fifa_ranking=11)
        england = Country(name='England', code='ENG', confederation='UEFA', fifa_ranking=4)
        egypt = Country(name='Egypt', name_ar='مصر', code='EGY', confederation='CAF', fifa_ranking=36)
        senegal = Country(name='Senegal', code='SEN', confederation='CAF', fifa_ranking=18)
        nigeria = Country(name='Nigeria', code='NGA', confederation='CAF', fifa_ranking=28)

        db.session.add_all([morocco, spain, portugal, brazil, argentina, france, germany, england, egypt, senegal, nigeria])
        db.session.commit()

        # ============================================================================
        # MOROCCAN CITIES (Host Cities for 2030)
        # ============================================================================
        print("Creating Moroccan cities...")
        casablanca = City(
            name='Casablanca',
            name_ar='الدار البيضاء',
            name_fr='Casablanca',
            country_id=morocco.id,
            description='Morocco\'s largest city and economic hub.',
            population=3359000,
            timezone='Africa/Casablanca',
            is_host_city=True,
            host_city_info='Host city for 2030 FIFA World Cup matches',
            attractions=['Hassan II Mosque', 'Morocco Mall', 'Old Medina', 'Corniche']
        )
        casablanca.save()

        rabat = City(
            name='Rabat',
            name_ar='الرباط',
            name_fr='Rabat',
            country_id=morocco.id,
            description='Capital city of Morocco, rich in history and culture.',
            population=580000,
            timezone='Africa/Casablanca',
            is_host_city=True,
            host_city_info='Capital city hosting 2030 World Cup matches',
            attractions=['Kasbah of the Udayas', 'Hassan Tower', 'Royal Palace']
        )
        rabat.save()

        marrakech = City(
            name='Marrakech',
            name_ar='مراكش',
            name_fr='Marrakech',
            country_id=morocco.id,
            description='Famous tourist destination known as the "Red City".',
            population=928850,
            timezone='Africa/Casablanca',
            is_host_city=True,
            host_city_info='Major tourist city hosting World Cup matches',
            attractions=['Jemaa el-Fnaa', 'Koutoubia Mosque', 'Bahia Palace', 'Majorelle Garden']
        )
        marrakech.save()

        fes = City(
            name='Fes',
            name_ar='فاس',
            name_fr='Fès',
            country_id=morocco.id,
            description='Morocco\'s cultural and spiritual capital.',
            population=1150000,
            timezone='Africa/Casablanca',
            is_host_city=True,
            attractions=['Fes el-Bali', 'Al Quaraouiyine', 'Bou Inania Madrasa']
        )
        fes.save()

        tangier = City(
            name='Tangier',
            name_ar='طنجة',
            name_fr='Tanger',
            country_id=morocco.id,
            description='Port city on the Strait of Gibraltar.',
            population=947952,
            timezone='Africa/Casablanca',
            is_host_city=True,
            attractions=['Cape Spartel', 'Hercules Caves', 'Kasbah Museum']
        )
        tangier.save()

        agadir = City(
            name='Agadir',
            name_ar='أكادير',
            name_fr='Agadir',
            country_id=morocco.id,
            description='Popular beach resort city.',
            population=421844,
            timezone='Africa/Casablanca',
            is_host_city=True,
            attractions=['Agadir Beach', 'Souk El Had', 'Agadir Oufella']
        )
        agadir.save()

        # ============================================================================
        # STADIUMS
        # ============================================================================
        print("Creating stadiums...")
        grand_stade_casablanca = Stadium(
            name='Grand Stade de Casablanca',
            name_ar='الملعب الكبير للدار البيضاء',
            name_fr='Grand Stade de Casablanca',
            city_id=casablanca.id,
            capacity=93000,
            opened_year=2028,
            description='The largest stadium in Morocco, built for the 2030 World Cup.',
            is_worldcup_venue=True,
            facilities=['VIP Boxes', 'Press Center', 'Training Facilities', 'Museum']
        )
        grand_stade_casablanca.save()

        prince_moulay_abdellah = Stadium(
            name='Prince Moulay Abdellah Stadium',
            name_ar='ملعب الأمير مولاي عبد الله',
            name_fr='Stade Prince Moulay Abdellah',
            city_id=rabat.id,
            capacity=53000,
            opened_year=1983,
            description='Main stadium in Rabat, renovated for 2030 World Cup.',
            is_worldcup_venue=True,
            renovation_info='Major renovation completed in 2027-2028'
        )
        prince_moulay_abdellah.save()

        marrakech_stadium = Stadium(
            name='Marrakech Stadium',
            name_ar='ملعب مراكش',
            name_fr='Stade de Marrakech',
            city_id=marrakech.id,
            capacity=45000,
            opened_year=2011,
            description='Modern stadium in the heart of Marrakech.',
            is_worldcup_venue=True
        )
        marrakech_stadium.save()

        fes_stadium = Stadium(
            name='Complexe Sportif de Fès',
            name_ar='المركب الرياضي فاس',
            name_fr='Complexe Sportif de Fès',
            city_id=fes.id,
            capacity=45000,
            opened_year=2003,
            is_worldcup_venue=True
        )
        fes_stadium.save()

        tangier_stadium = Stadium(
            name='Ibn Batouta Stadium',
            name_ar='ملعب ابن بطوطة',
            name_fr='Stade Ibn Batouta',
            city_id=tangier.id,
            capacity=45000,
            opened_year=2011,
            is_worldcup_venue=True
        )
        tangier_stadium.save()

        agadir_stadium = Stadium(
            name='Adrar Stadium',
            name_ar='ملعب أدرار',
            name_fr='Stade Adrar',
            city_id=agadir.id,
            capacity=45000,
            opened_year=2013,
            is_worldcup_venue=True
        )
        agadir_stadium.save()

        # ============================================================================
        # TEAMS
        # ============================================================================
        print("Creating teams...")
        morocco_team = Team(
            name='Morocco National Team',
            name_ar='المنتخب المغربي',
            name_fr='Équipe du Maroc',
            country_id=morocco.id,
            nickname='Atlas Lions',
            founded=1928,
            description='Morocco national football team, one of Africa\'s strongest teams.',
            fifa_ranking=13,
            confederation='CAF'
        )
        morocco_team.save()

        spain_team = Team(
            name='Spain National Team',
            country_id=spain.id,
            nickname='La Roja',
            fifa_ranking=8,
            confederation='UEFA'
        )
        spain_team.save()

        portugal_team = Team(
            name='Portugal National Team',
            country_id=portugal.id,
            nickname='Seleção',
            fifa_ranking=6,
            confederation='UEFA'
        )
        portugal_team.save()

        brazil_team = Team(name='Brazil National Team', country_id=brazil.id, nickname='Seleção', confederation='CONMEBOL')
        argentina_team = Team(name='Argentina National Team', country_id=argentina.id, nickname='La Albiceleste', confederation='CONMEBOL')
        france_team = Team(name='France National Team', country_id=france.id, nickname='Les Bleus', confederation='UEFA')
        germany_team = Team(name='Germany National Team', country_id=germany.id, nickname='Die Mannschaft', confederation='UEFA')
        england_team = Team(name='England National Team', country_id=england.id, nickname='The Three Lions', confederation='UEFA')

        for team in [brazil_team, argentina_team, france_team, germany_team, england_team]:
            team.save()

        # ============================================================================
        # TOURNAMENTS
        # ============================================================================
        print("Creating tournaments...")
        worldcup_2030 = Tournament(
            name='FIFA World Cup 2030',
            name_ar='كأس العالم لكرة القدم 2030',
            name_fr='Coupe du Monde de la FIFA 2030',
            year=2030,
            description='The 2030 FIFA World Cup, co-hosted by Morocco, Spain, and Portugal.',
            tournament_type='World Cup',
            start_date=datetime(2030, 6, 11),
            end_date=datetime(2030, 7, 19),
            main_stadium_id=grand_stade_casablanca.id,
            status='upcoming',
            is_featured=True,
            is_worldcup_2030=True
        )
        worldcup_2030.save()

        # Add teams to 2030 World Cup
        worldcup_2030.teams.extend([
            morocco_team, spain_team, portugal_team, brazil_team,
            argentina_team, france_team, germany_team, england_team
        ])
        db.session.commit()

        # African Cup of Nations 2025
        afcon_2025 = Tournament(
            name='Africa Cup of Nations 2025',
            name_ar='كأس الأمم الأفريقية 2025',
            year=2025,
            tournament_type='African Cup',
            start_date=datetime(2025, 6, 15),
            end_date=datetime(2025, 7, 13),
            status='upcoming',
            is_featured=True
        )
        afcon_2025.save()

        # ============================================================================
        # NEWS CATEGORIES
        # ============================================================================
        print("Creating news categories...")
        categories_data = [
            ('World Cup 2030', 'worldcup-2030', 'Latest news about the 2030 FIFA World Cup', 'trophy', '#FFD700'),
            ('Teams & Players', 'teams-players', 'Team news, player transfers, and rosters', 'users', '#007bff'),
            ('Tournaments', 'tournaments', 'Coverage of various football tournaments', 'calendar', '#28a745'),
            ('Host Cities', 'host-cities', 'Information about host cities and venues', 'map-marker', '#dc3545'),
            ('Travel & Tourism', 'travel-tourism', 'Travel guides and tourism information', 'plane', '#17a2b8'),
            ('Tickets & Events', 'tickets-events', 'Ticketing and event information', 'ticket', '#ffc107'),
        ]

        categories = []
        for idx, (name, slug, desc, icon, color) in enumerate(categories_data):
            cat = Category(
                name=name,
                slug=slug,
                description=desc,
                icon=icon,
                color=color,
                order=idx,
                is_active=True
            )
            db.session.add(cat)
            categories.append(cat)
        db.session.commit()

        # ============================================================================
        # TAGS
        # ============================================================================
        print("Creating tags...")
        tags_data = ['Morocco', 'World Cup', '2030', 'FIFA', 'Atlas Lions', 'Stadiums',
                     'Host Cities', 'Tourism', 'Tickets', 'Schedule', 'Teams']

        tags = []
        for tag_name in tags_data:
            tag = Tag(name=tag_name)
            tag.save()
            tags.append(tag)

        # ============================================================================
        # NEWS ARTICLES
        # ============================================================================
        print("Creating news articles...")
        article1 = NewsArticle(
            author_id=editor.id,
            category_id=categories[0].id,
            tournament_id=worldcup_2030.id,
            title='Morocco Unveils Stunning New Grand Stade de Casablanca',
            title_ar='المغرب يكشف عن الملعب الكبير الجديد المذهل في الدار البيضاء',
            title_fr='Le Maroc dévoile le nouveau Grand Stade de Casablanca',
            summary='Morocco has unveiled its flagship venue for the 2030 FIFA World Cup, the magnificent Grand Stade de Casablanca with a capacity of 93,000 spectators.',
            content='''Morocco has officially unveiled the Grand Stade de Casablanca, a state-of-the-art football stadium that will serve as the centerpiece venue for the 2030 FIFA World Cup.

With a capacity of 93,000 spectators, this architectural marvel represents Morocco's commitment to hosting a world-class tournament. The stadium features cutting-edge technology, sustainable design elements, and traditional Moroccan architectural influences.

The venue will host the opening ceremony and several key matches during the tournament, including potential semi-final and final matches. Construction is expected to be completed by 2028, allowing ample time for testing and preparation.''',
            status=NewsStatus.PUBLISHED,
            is_featured=True,
            is_breaking=True,
            published_at=datetime.utcnow()
        )
        article1.save()
        article1.tags.extend([tags[0], tags[1], tags[2], tags[5]])
        db.session.commit()

        article2 = NewsArticle(
            author_id=editor.id,
            category_id=categories[1].id,
            tournament_id=worldcup_2030.id,
            title='Atlas Lions Prepare for Historic Home World Cup',
            summary='The Morocco national team begins preparations for their historic opportunity to compete in a home World Cup in 2030.',
            content='''The Atlas Lions are gearing up for what promises to be the most significant tournament in Moroccan football history - a home World Cup in 2030.

After their historic semi-final run in Qatar 2022, expectations are high for Morocco to deliver on home soil. The team has begun early preparations with a focus on developing young talent and building experience.

Coach Walid Regragui emphasized the importance of this preparation period: "We have a unique opportunity to showcase Moroccan football to the world. Every training session, every match from now until 2030 is part of our journey."

The Moroccan Football Federation has announced enhanced training facilities and youth development programs to ensure the team is at peak performance for 2030.''',
            status=NewsStatus.PUBLISHED,
            is_featured=True,
            published_at=datetime.utcnow() - timedelta(hours=5)
        )
        article2.save()
        article2.tags.extend([tags[0], tags[1], tags[4]])
        db.session.commit()

        article3 = NewsArticle(
            author_id=editor.id,
            category_id=categories[3].id,
            title='Discover Marrakech: Host City Guide for World Cup 2030',
            title_fr='Découvrez Marrakech: Guide de la ville hôte pour la Coupe du Monde 2030',
            summary='Complete guide to Marrakech, one of Morocco\'s most enchanting host cities for the 2030 FIFA World Cup.',
            content='''Marrakech, known as the "Red City," will welcome thousands of football fans during the 2030 FIFA World Cup. This ancient city combines rich history, vibrant culture, and modern amenities.

**Must-Visit Attractions:**
- Jemaa el-Fnaa: The famous central square bustling with activity
- Koutoubia Mosque: The city's largest and most famous mosque
- Bahia Palace: A stunning example of Moroccan architecture
- Majorelle Garden: Beautiful botanical garden and museum

**Getting Around:**
Marrakech offers various transportation options including taxis, buses, and the historic horse-drawn carriages called "calèches."

**Where to Stay:**
From luxury riads to modern hotels, Marrakech offers accommodations for every budget. Book early as the city will be extremely popular during the World Cup.

The Marrakech Stadium will host several group stage matches and potentially knockout round games.''',
            status=NewsStatus.PUBLISHED,
            published_at=datetime.utcnow() - timedelta(days=1)
        )
        article3.save()
        article3.tags.extend([tags[0], tags[6], tags[7]])
        db.session.commit()

        # ============================================================================
        # LODGING
        # ============================================================================
        print("Creating lodging entries...")
        hotel1 = Lodging(
            city_id=casablanca.id,
            name='Hotel Casablanca Hyatt Regency',
            type='Hotel',
            description='Luxury 5-star hotel in the heart of Casablanca with stunning ocean views.',
            address='Place des Nations Unies, Casablanca',
            phone='+212 522 431234',
            email='info@hyattcasablanca.com',
            star_rating=5,
            price_range='$$$$',
            amenities=['Pool', 'Spa', 'Restaurant', 'Gym', 'Free WiFi', 'Conference Rooms'],
            is_active=True,
            is_verified=True,
            is_featured=True
        )
        hotel1.save()

        riad1 = Lodging(
            city_id=marrakech.id,
            name='Riad Marrakech Traditional',
            name_ar='رياض مراكش التقليدي',
            type='Riad',
            description='Authentic traditional Moroccan riad in the heart of the Medina.',
            address='Derb Sidi Bouloukat, Medina, Marrakech',
            phone='+212 524 385678',
            star_rating=4,
            price_range='$$$',
            amenities=['Rooftop Terrace', 'Traditional Breakfast', 'Free WiFi', 'Airport Transfer'],
            is_active=True,
            is_verified=True
        )
        riad1.save()

        # ============================================================================
        # RESTAURANTS
        # ============================================================================
        print("Creating restaurant entries...")
        restaurant1 = Restaurant(
            city_id=casablanca.id,
            name='Rick\'s Café',
            cuisine_type='Moroccan/International',
            description='Legendary restaurant inspired by the classic film Casablanca.',
            address='248 Boulevard Sour Jdid, Casablanca',
            phone='+212 522 274207',
            price_range='$$$',
            specialties=['Tajine', 'Couscous', 'Pastilla', 'Live Music'],
            is_active=True,
            is_verified=True,
            is_featured=True
        )
        restaurant1.save()

        restaurant2 = Restaurant(
            city_id=marrakech.id,
            name='Le Foundouk',
            name_fr='Le Foundouk',
            cuisine_type='Moroccan Fine Dining',
            description='Refined Moroccan cuisine in a beautifully restored medina building.',
            address='55 Souk Hal Fassi, Kat Ben Nahid, Marrakech',
            phone='+212 524 378190',
            price_range='$$$',
            specialties=['Modern Moroccan Cuisine', 'Wine Selection', 'Rooftop Dining'],
            is_active=True,
            is_verified=True
        )
        restaurant2.save()

        # ============================================================================
        # HOSPITALS
        # ============================================================================
        print("Creating hospital entries...")
        hospital1 = Hospital(
            city_id=casablanca.id,
            name='Clinique Internationale de Casablanca',
            type='Hospital',
            description='Modern private hospital with international standards.',
            address='Rue Ahmed El Mokri, Casablanca',
            phone='+212 522 489999',
            emergency_phone='+212 522 489911',
            services=['Emergency Care', 'Surgery', 'Cardiology', 'Orthopedics'],
            languages_spoken=['Arabic', 'French', 'English'],
            is_active=True,
            is_verified=True,
            is_24_hours=True
        )
        hospital1.save()

        # ============================================================================
        # ATTORNEYS
        # ============================================================================
        print("Creating attorney entries...")
        attorney1 = Attorney(
            city_id=casablanca.id,
            name='Mohammed Alami',
            firm_name='Alami & Associates Law Firm',
            description='International law firm specializing in business and immigration law.',
            address='Twin Center, Boulevard Zerktouni, Casablanca',
            phone='+212 522 978888',
            email='contact@alamilaw.ma',
            specializations=['Business Law', 'Immigration', 'Contract Law', 'International Law'],
            languages=['Arabic', 'French', 'English'],
            years_experience=15,
            is_active=True,
            is_verified=True
        )
        attorney1.save()

        # ============================================================================
        # CLASSIFIED CATEGORIES
        # ============================================================================
        print("Creating classified categories...")
        classified_cats_data = [
            ('Tickets', 'tickets', 'Buy and sell World Cup tickets'),
            ('Accommodation', 'accommodation', 'Short-term rentals and homestays'),
            ('Transportation', 'transportation', 'Car rentals and transport services'),
            ('Merchandise', 'merchandise', 'Official and unofficial World Cup merchandise'),
            ('Services', 'services', 'Tour guides, interpreters, and other services'),
        ]

        classified_cats = []
        for idx, (name, slug, desc) in enumerate(classified_cats_data):
            cat = ClassifiedCategory(
                name=name,
                slug=slug,
                description=desc,
                order=idx,
                is_active=True
            )
            cat.save()
            classified_cats.append(cat)

        # ============================================================================
        # CLASSIFIED ADS
        # ============================================================================
        print("Creating classified ads...")
        ad1 = ClassifiedAd(
            user_id=sponsor.id,
            category_id=classified_cats[1].id,
            title='Luxury Apartment in Casablanca - World Cup 2030',
            description='Beautiful 3-bedroom apartment available for rent during World Cup 2030. Walking distance to Grand Stade. Fully furnished with modern amenities.',
            price=3000,
            currency='MAD',
            location='Casablanca',
            contact_name='Ahmed Hassan',
            contact_phone='+212 661 234567',
            contact_email='ahmed@example.com',
            status=AdStatus.APPROVED
        )
        db.session.add(ad1)

        ad2 = ClassifiedAd(
            user_id=sponsor.id,
            category_id=classified_cats[2].id,
            title='Private Driver & Tour Guide Services',
            description='Experienced driver offering private transport and guided tours throughout Morocco during World Cup. Multilingual (Arabic, French, English, Spanish).',
            price=500,
            currency='MAD',
            location='All Cities',
            contact_name='Fatima Zahra',
            contact_phone='+212 662 345678',
            status=AdStatus.APPROVED
        )
        db.session.add(ad2)
        db.session.commit()

        # ============================================================================
        # WORLD CUP 2030 SPECIAL PAGE
        # ============================================================================
        print("Creating World Cup 2030 special content...")
        wc2030 = WorldCup2030(
            title='Morocco World Cup 2030',
            title_ar='كأس العالم المغرب 2030',
            title_fr='Coupe du Monde Maroc 2030',
            description='Morocco, along with Spain and Portugal, will co-host the 2030 FIFA World Cup, marking a historic moment for African and Moroccan football.',
            description_ar='سيستضيف المغرب، إلى جانب إسبانيا والبرتغال، كأس العالم لكرة القدم 2030، مما يشكل لحظة تاريخية لكرة القدم الأفريقية والمغربية.',
            description_fr='Le Maroc, avec l\'Espagne et le Portugal, accueillera la Coupe du Monde FIFA 2030, marquant un moment historique pour le football africain et marocain.',
            start_date=datetime(2030, 6, 11),
            end_date=datetime(2030, 7, 19),
            host_countries=['Morocco', 'Spain', 'Portugal'],
            host_cities_info={
                'morocco': ['Casablanca', 'Rabat', 'Marrakech', 'Fes', 'Tangier', 'Agadir'],
                'spain': ['Madrid', 'Barcelona', 'Seville'],
                'portugal': ['Lisbon', 'Porto']
            },
            stadiums_info={
                'morocco': [
                    {'name': 'Grand Stade de Casablanca', 'capacity': 93000, 'city': 'Casablanca'},
                    {'name': 'Prince Moulay Abdellah Stadium', 'capacity': 53000, 'city': 'Rabat'},
                    {'name': 'Marrakech Stadium', 'capacity': 45000, 'city': 'Marrakech'},
                ]
            },
            qualified_teams=[
                {'name': 'Morocco', 'confederation': 'CAF', 'status': 'Host'},
                {'name': 'Spain', 'confederation': 'UEFA', 'status': 'Host'},
                {'name': 'Portugal', 'confederation': 'UEFA', 'status': 'Host'},
            ],
            about_morocco='''Morocco is a North African country known for its rich history, diverse culture, and stunning landscapes. From the bustling souks of Marrakech to the blue streets of Chefchaouen, from the Sahara Desert to the Atlas Mountains, Morocco offers visitors an unforgettable experience.

The country has a strong football tradition, with the national team (Atlas Lions) achieving historic success, including a semi-final appearance at the 2022 FIFA World Cup in Qatar - the first African team to reach that stage.''',
            tourism_info='''Morocco offers world-class tourism infrastructure with hotels, riads, restaurants, and attractions to suit every taste and budget. Major cities are well-connected by modern highways, trains, and domestic flights.

Best time to visit: Spring (March-May) and Fall (September-November) offer pleasant weather. Summer can be hot, especially inland.

Currency: Moroccan Dirham (MAD)
Languages: Arabic and Berber (official), French widely spoken, English increasingly common in tourist areas.''',
            tickets_info='Ticket information for the 2030 FIFA World Cup will be announced by FIFA closer to the event. Stay tuned to official FIFA channels and this website for updates.',
            is_published=True
        )
        db.session.add(wc2030)
        db.session.commit()

        print("\n" + "="*80)
        print("Database initialized successfully!")
        print("="*80)
        print("\nSample credentials:")
        print("-" * 80)
        print("Admin User:")
        print("  Username: admin")
        print("  Password: admin123")
        print("\nEditor User:")
        print("  Username: editor")
        print("  Password: editor123")
        print("\nSponsor User:")
        print("  Username: sponsor")
        print("  Password: sponsor123")
        print("="*80)


if __name__ == '__main__':
    init_database()
