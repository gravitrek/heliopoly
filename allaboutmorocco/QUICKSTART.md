# Quick Start Guide - All About Morocco

Get your comprehensive Morocco website up and running in minutes!

## Prerequisites Check

Before starting, ensure you have:
- ✅ Python 3.8+ installed
- ✅ Node.js 16+ installed
- ✅ PostgreSQL 12+ installed and running
- ✅ Git installed

## Quick Setup (5 Minutes)

### Step 1: Database Setup

\`\`\`bash
# Start PostgreSQL (if not running)
sudo service postgresql start

# Create database and user
sudo -u postgres psql << EOF
CREATE DATABASE allaboutmorocco_db;
CREATE USER morocco_user WITH PASSWORD 'morocco2025';
GRANT ALL PRIVILEGES ON DATABASE allaboutmorocco_db TO morocco_user;
ALTER USER morocco_user CREATEDB;
\q
EOF
\`\`\`

### Step 2: Backend Setup

\`\`\`bash
cd /home/user/heliopoly/allaboutmorocco/backend

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies (takes 2-3 minutes)
pip install -r requirements.txt

# Set up environment
cp .env.example .env
# Edit .env if needed (default values work for local development)

# Initialize database
python manage.py migrate

# Create admin user
python manage.py createsuperuser
# Username: admin
# Email: admin@allaboutmorocco.com
# Password: (choose a password)
\`\`\`

### Step 3: Generate Content (5000+ Pages)

\`\`\`bash
# From the allaboutmorocco root directory
cd /home/user/heliopoly/allaboutmorocco
python scripts/generate_content.py
\`\`\`

This creates:
- 60+ Categories
- 50+ Cities
- 3000+ Articles
- 300+ Attractions
- 150+ Recipes
- 100+ Events
- 600+ Accommodations
- 100+ Travel Guides

**Total: 5000+ pages of Morocco content!**

### Step 4: Start Backend Server

\`\`\`bash
cd /home/user/heliopoly/allaboutmorocco/backend
source venv/bin/activate
python manage.py runserver
\`\`\`

Backend is now running at:
- 🌐 API: http://localhost:8000/api
- 👤 Admin: http://localhost:8000/admin

### Step 5: Frontend Setup (New Terminal)

\`\`\`bash
cd /home/user/heliopoly/allaboutmorocco/frontend

# Install dependencies (takes 1-2 minutes)
npm install

# Set up environment
cp .env.example .env

# Start development server
npm run dev
\`\`\`

Frontend is now running at:
- 🌐 Website: http://localhost:3000

## Access Your Site

### Public Website
Visit http://localhost:3000 to see:
- Homepage with featured content
- City pages
- Article listings
- Recipe database
- Event calendar
- And 5000+ more pages!

### Admin Panel
Visit http://localhost:8000/admin to:
- Manage all content
- Add/edit cities, articles, recipes
- Configure sponsors
- View analytics

## Testing the Content

Try these URLs:
- http://localhost:3000/cities/marrakech
- http://localhost:3000/articles
- http://localhost:3000/recipes
- http://localhost:3000/attractions
- http://localhost:3000/events

## API Examples

Test the API directly:
\`\`\`bash
# Get all cities
curl http://localhost:8000/api/cities/

# Get Marrakech details
curl http://localhost:8000/api/cities/marrakech/

# Get articles
curl http://localhost:8000/api/articles/

# Get recipes
curl http://localhost:8000/api/recipes/
\`\`\`

## Common Issues & Solutions

### Issue: Port already in use
\`\`\`bash
# For backend (port 8000)
python manage.py runserver 8001

# For frontend (port 3000)
npm run dev -- --port 3001
\`\`\`

### Issue: Database connection error
\`\`\`bash
# Check PostgreSQL is running
sudo service postgresql status

# Start if not running
sudo service postgresql start

# Test connection
psql -U morocco_user -d allaboutmorocco_db -h localhost
\`\`\`

### Issue: Missing dependencies
\`\`\`bash
# Backend
cd backend
source venv/bin/activate
pip install -r requirements.txt

# Frontend
cd frontend
rm -rf node_modules package-lock.json
npm install
\`\`\`

## Next Steps

1. **Customize Content**: Use Django admin to add/edit content
2. **Configure Sponsors**: Add sponsors through admin panel
3. **Customize Design**: Edit frontend components in `frontend/src`
4. **Add Images**: Upload images through admin or place in media folders
5. **Deploy**: See DEPLOYMENT.md for production setup

## Production Deployment

For production deployment to allaboutmorocco.com, see:
- DEPLOYMENT.md for detailed deployment guide
- README.md for complete documentation

## Need Help?

- Check README.md for complete documentation
- Review Django logs in terminal
- Check browser console for frontend errors
- Verify database connection in .env file

---

**Congratulations! Your comprehensive Morocco website is ready!** 🇲🇦

Total pages created: 5000+
Visit http://localhost:3000 to explore!
