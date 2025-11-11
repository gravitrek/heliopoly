# moroccoworldcup.com

**Your Complete Guide to FIFA World Cup 2030 in Morocco**

An extensive website for football news, tournaments, host cities, stadiums, and travel information related to the 2030 FIFA World Cup and other football events in Morocco.

## Features

### Core Functionality
- **News Management**: Comprehensive news system with categories, tags, featured articles, and breaking news
- **Tournament Coverage**: Complete tournament management including teams, rosters, schedules, and results
- **Geographic Information**: Detailed information about host cities, stadiums, and venues
- **Directory Services**: Comprehensive directories for lodging, restaurants, hospitals, and attorneys
- **Classified Ads**: User-submitted classifieds for tickets, accommodation, services, and merchandise
- **Special 2030 World Cup Section**: Dedicated landing page for the historic 2030 FIFA World Cup

### User Roles
- **Admin**: Full access to all content management features
- **Editor**: Can create and publish news articles and content
- **Sponsor**: Can post featured classifieds and sponsored content
- **User**: Can browse content and post classifieds

### Multi-language Support
- English, French, and Arabic content support
- Translatable fields for all major content types

## Technology Stack

- **Backend**: Python Flask
- **Database**: PostgreSQL with SQLAlchemy ORM
- **Frontend**: Bootstrap 5, Font Awesome, jQuery
- **Templating**: Jinja2

## Installation

### Prerequisites
- Python 3.8+
- PostgreSQL 12+
- pip (Python package manager)

### Setup Steps

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/heliopoly.git
cd heliopoly
```

2. **Create virtual environment**
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment**
Create a `.env` file in the root directory:
```env
SECRET_KEY=your-secret-key-here
DATABASE_NAME=dirlabas_db
DATABASE_USER=dirlabas_user
DATABASE_PASSWORD=dirlabas2025
DATABASE_HOST=localhost
DATABASE_PORT=5432
```

5. **Create PostgreSQL database**
```bash
sudo -u postgres psql
CREATE DATABASE dirlabas_db;
CREATE USER dirlabas_user WITH PASSWORD 'dirlabas2025';
GRANT ALL PRIVILEGES ON DATABASE dirlabas_db TO dirlabas_user;
\q
```

6. **Initialize database**
```bash
python init_db.py
```

This will create all tables and populate the database with sample data including:
- 3 users (admin, editor, sponsor)
- Countries and host cities
- Stadiums and venues
- Sample news articles
- Directory entries
- Classified ads
- 2030 World Cup content

7. **Run the application**
```bash
python run.py
```

The application will be available at `http://localhost:5000`

## Default User Credentials

### Admin User
- **Username**: admin
- **Password**: admin123
- **Access**: Full system access

### Editor User
- **Username**: editor
- **Password**: editor123
- **Access**: Content creation and publishing

### Sponsor User
- **Username**: sponsor
- **Password**: sponsor123
- **Access**: Featured listings and classifieds

## Project Structure

```
heliopoly/
├── app/
│   ├── __init__.py          # Flask application factory
│   ├── admin/               # Admin interface routes
│   ├── api/                 # API endpoints
│   ├── forms/               # Form management
│   ├── leads/               # Lead capture (legacy)
│   ├── main/                # Main public routes
│   ├── pages/               # Page management (legacy)
│   └── templates/
│       ├── base.html        # Base template with navigation & footer
│       └── main/            # Public-facing templates
├── models.py                # Database models
├── config.py                # Application configuration
├── init_db.py               # Database initialization script
├── run.py                   # Application entry point
├── requirements.txt         # Python dependencies
└── README.md                # This file
```

## Database Models

### Core Models
- **User**: User accounts with role-based permissions
- **Country**: Country information and FIFA rankings
- **City**: Host cities with tourism information
- **Stadium**: Stadium details and capacities
- **Tournament**: Tournament information and schedules
- **Team**: National teams and rosters
- **Roster**: Player information per tournament

### Content Models
- **NewsArticle**: News articles with multi-language support
- **Category**: News categories
- **Tag**: Article tags
- **WorldCup2030**: Special 2030 World Cup content

### Directory Models
- **Lodging**: Hotels, riads, and accommodations
- **Restaurant**: Dining establishments
- **Hospital**: Medical facilities
- **Attorney**: Legal services

### Classified Models
- **ClassifiedAd**: User-submitted classifieds
- **ClassifiedCategory**: Ad categories

## Key Routes

### Public Routes
- `/` - Homepage with aggregated content
- `/news` - News listing
- `/news/<slug>` - News article detail
- `/tournaments` - Tournament listing
- `/tournament/<slug>` - Tournament detail
- `/cities` - Host cities listing
- `/city/<slug>` - City detail
- `/stadiums` - Stadium listing
- `/stadium/<slug>` - Stadium detail
- `/lodging` - Accommodation directory
- `/restaurants` - Restaurant directory
- `/hospitals` - Medical services
- `/attorneys` - Legal services
- `/classifieds` - Classified ads
- `/worldcup-2030` - Special 2030 World Cup page

### Admin Routes
- `/admin` - Admin dashboard (requires admin login)

## Development

To run in development mode:

```bash
export FLASK_ENV=development
python run.py
```

## Contributing

This project is built for moroccoworldcup.com. For contributions or modifications, please contact the development team.

## License

Copyright © 2025 moroccoworldcup.com - All rights reserved

**Made by [Biz Jahiz](https://bizjahiz.com)**

Visit [bizjahiz.com](https://bizjahiz.com) for web development services.

## Support

For support or inquiries:
- Website: moroccoworldcup.com
- Developer: [bizjahiz.com](https://bizjahiz.com)

---

**moroccoworldcup.com** - Your Complete Guide to FIFA World Cup 2030 in Morocco
