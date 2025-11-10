# All About Morocco - Comprehensive Morocco Website

A comprehensive website featuring 5000+ pages of Morocco content including cities, attractions, recipes, events, accommodations, and travel guides. Built with Django REST Framework backend and React frontend.

## 🇲🇦 Features

- **5000+ Pages of Content**: Comprehensive information about Morocco
- **Multiple Content Types**: Cities, Attractions, Recipes, Events, Accommodations, Travel Guides
- **Dynamic Sponsor Management**: Flexible sponsorship system with multiple tiers
- **Responsive Design**: Mobile-friendly interface with Tailwind CSS
- **SEO Optimized**: Meta tags, sitemaps, and search-friendly URLs
- **Advanced Search**: Full-text search across all content
- **Rich Content Editor**: CKEditor integration for content management
- **REST API**: Complete API for all content types
- **Admin Dashboard**: Django admin for content management

## 🏗️ Technology Stack

### Backend
- **Django 5.0** - Web framework
- **Django REST Framework** - API development
- **PostgreSQL** - Database
- **Redis** - Caching
- **CKEditor** - Rich text editing
- **Celery** - Task queue

### Frontend
- **React 18** - UI framework
- **Vite** - Build tool
- **React Router** - Navigation
- **Axios** - HTTP client
- **Tailwind CSS** - Styling
- **React Icons** - Icon library

## 📋 Prerequisites

- Python 3.8+
- Node.js 16+
- PostgreSQL 12+
- Redis (optional, for caching)

## 🚀 Quick Start

### 1. Clone the Repository

\`\`\`bash
cd /home/user/heliopoly/allaboutmorocco
\`\`\`

### 2. Backend Setup

\`\`\`bash
cd backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\\Scripts\\activate

# Install dependencies
pip install -r requirements.txt

# Create environment file
cp .env.example .env
# Edit .env with your database credentials

# Create database
createdb allaboutmorocco_db

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Generate content (creates 5000+ pages)
cd ..
python scripts/generate_content.py

# Run development server
cd backend
python manage.py runserver
\`\`\`

Backend will be available at: http://localhost:8000
Admin panel at: http://localhost:8000/admin

### 3. Frontend Setup

\`\`\`bash
cd frontend

# Install dependencies
npm install

# Create environment file
cp .env.example .env

# Run development server
npm run dev
\`\`\`

Frontend will be available at: http://localhost:3000

## 📊 Content Generation

The content generation script creates comprehensive Morocco content:

\`\`\`bash
python scripts/generate_content.py
\`\`\`

This generates:
- 60+ Categories
- 50+ Cities with detailed information
- 3000+ Articles covering all aspects of Morocco
- 300+ Attractions across cities
- 150+ Authentic Moroccan recipes
- 100+ Events and festivals
- 600+ Accommodation listings
- 100+ Travel guides

**Total: 5000+ pages of content**

## 🎨 Content Types

### Cities & Regions
- Imperial Cities (Marrakech, Fez, Rabat, Meknes)
- Coastal Cities (Casablanca, Tangier, Essaouira)
- Desert Regions (Ouarzazate, Merzouga, Zagora)
- Mountain Regions (Chefchaouen, Ifrane, Azrou)

### Attractions
- Historical Sites
- Museums
- Natural Wonders
- UNESCO World Heritage Sites
- Beaches & Mountains
- Markets & Souks

### Recipes
- Tagines & Stews
- Couscous Dishes
- Street Food
- Desserts & Pastries
- Moroccan Tea & Beverages

### Events & Festivals
- Music Festivals
- Cultural Celebrations
- Religious Events
- Regional Festivals

### Accommodations
- Hotels & Resorts
- Traditional Riads
- Hostels & Guesthouses
- Luxury Villas

### Travel Guides
- City Guides
- Itineraries
- Budget Guides
- Safety Tips
- Transportation Guides

## 💼 Sponsor Management

Dynamic sponsor system with multiple tiers:

- **Bronze Tier**: $99/month - Basic visibility
- **Silver Tier**: $299/month - Featured placement
- **Gold Tier**: $599/month - Premium placement
- **Platinum Tier**: $1299/month - Exclusive sponsorship

Sponsors can be dynamically added and managed through the Django admin panel.

## 🔌 API Endpoints

### Content Endpoints

\`\`\`
GET  /api/categories/          - List categories
GET  /api/categories/:slug/    - Category detail

GET  /api/cities/              - List cities
GET  /api/cities/:slug/        - City detail
GET  /api/cities/:slug/articles/     - City articles
GET  /api/cities/:slug/attractions/  - City attractions

GET  /api/articles/            - List articles
GET  /api/articles/:slug/      - Article detail
GET  /api/articles/:slug/related/    - Related articles

GET  /api/attractions/         - List attractions
GET  /api/attractions/:slug/   - Attraction detail

GET  /api/recipes/             - List recipes
GET  /api/recipes/:slug/       - Recipe detail

GET  /api/events/              - List events
GET  /api/events/:slug/        - Event detail

GET  /api/accommodations/      - List accommodations
GET  /api/accommodations/:slug/ - Accommodation detail

GET  /api/guides/              - List travel guides
GET  /api/guides/:slug/        - Guide detail
\`\`\`

### Sponsor Endpoints

\`\`\`
GET  /api/sponsor-tiers/       - List sponsor tiers
GET  /api/sponsors/            - List active sponsors
GET  /api/sponsor-placements/  - List placements
POST /api/sponsorship-inquiries/ - Submit inquiry
\`\`\`

## 🛠️ Development

### Running Tests

\`\`\`bash
# Backend tests
cd backend
python manage.py test

# Frontend tests
cd frontend
npm test
\`\`\`

### Database Migrations

\`\`\`bash
python manage.py makemigrations
python manage.py migrate
\`\`\`

### Creating New Content

Access the Django admin panel at http://localhost:8000/admin to:
- Add new cities, attractions, recipes
- Manage articles and blog posts
- Configure sponsors and placements
- Import/export data

## 🌐 Production Deployment

### Backend Deployment

\`\`\`bash
# Set production settings
export DEBUG=False
export SECRET_KEY=your-production-secret-key

# Collect static files
python manage.py collectstatic

# Run with Gunicorn
gunicorn morocco_cms.wsgi:application
\`\`\`

### Frontend Deployment

\`\`\`bash
# Build for production
npm run build

# Deploy dist/ folder to your hosting service
\`\`\`

### Recommended Hosting
- **Backend**: DigitalOcean, AWS, Heroku, Railway
- **Frontend**: Vercel, Netlify, Cloudflare Pages
- **Database**: Managed PostgreSQL (AWS RDS, DigitalOcean)

## 📱 Domain Configuration

Update these files for allaboutmorocco.com:

1. **Backend**: Update `ALLOWED_HOSTS` in settings.py
2. **Frontend**: Update `VITE_API_URL` and `VITE_SITE_URL` in .env
3. **CORS**: Add domain to `CORS_ALLOWED_ORIGINS`

## 🔒 Security

- Change `SECRET_KEY` in production
- Use environment variables for sensitive data
- Enable HTTPS/SSL for production
- Configure proper CORS settings
- Use strong database passwords
- Regular security updates

## 📈 Performance

- Redis caching for frequently accessed data
- Database query optimization with indexes
- Image optimization and CDN for media
- Lazy loading and code splitting in frontend
- Gzip compression for assets

## 🤝 Contributing

This is a custom project for allaboutmorocco.com. For modifications:

1. Create a feature branch
2. Make your changes
3. Test thoroughly
4. Submit for review

## 📄 License

Proprietary - All rights reserved for AllAboutMorocco.com

## 🆘 Support

For issues or questions:
- Check the documentation
- Review Django/React documentation
- Contact the development team

## 🎯 Project Structure

\`\`\`
allaboutmorocco/
├── backend/              # Django backend
│   ├── content/         # Content models & views
│   ├── sponsors/        # Sponsor management
│   ├── morocco_cms/     # Project settings
│   ├── media/          # Uploaded files
│   └── static/         # Static files
├── frontend/            # React frontend
│   ├── src/
│   │   ├── components/ # React components
│   │   ├── pages/      # Page components
│   │   ├── services/   # API services
│   │   └── styles/     # CSS files
│   └── public/         # Public assets
├── scripts/            # Utility scripts
│   └── generate_content.py  # Content generator
└── data/              # Data files (optional)
\`\`\`

## 🌟 Key Features Explained

### Dynamic Routing
Every content type has its own detail page with SEO-friendly URLs:
- `/cities/marrakech`
- `/articles/guide-to-fez`
- `/recipes/chicken-tagine`

### Search Functionality
Full-text search across all content types with filtering and pagination.

### Responsive Design
Mobile-first design using Tailwind CSS, works on all devices.

### Content Management
Easy-to-use Django admin interface for managing all content.

### API First
RESTful API allows for future mobile apps or integrations.

---

**Built with ❤️ for Morocco** 🇲🇦
