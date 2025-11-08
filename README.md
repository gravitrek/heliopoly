# Landing Page Generator (LPG)

A comprehensive Flask-based landing page generator that allows multiple members to create lead generation pages with customizable forms, templates, and multi-language support.

## Features

- 🎨 **Multiple Templates**: Choose from pre-built templates or create from scratch
- 📝 **Custom Forms**: Build forms with any fields and data types you need
- 🌍 **Multi-Language**: Automatic translation support for English, French, Spanish, and Arabic
- 📊 **Lead Management**: Track and manage all captured leads
- 📈 **Analytics**: View conversion rates and statistics
- 👥 **Multi-User**: Support for multiple users creating their own pages
- 🔧 **Admin Interface**: Comprehensive admin panel for service management
- 🎯 **Flexible Sections**: Add and customize sections on your pages
- 🖼️ **Image Upload**: Upload and manage images for your pages
- 📱 **Responsive**: All pages are mobile-friendly

## Installation

### Prerequisites

- Python 3.8 or higher
- PostgreSQL 12 or higher
- pip (Python package manager)

### Step 1: Clone the Repository

```bash
cd /home/user/heliopoly
```

### Step 2: Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment

Copy the example environment file and edit it:

```bash
cp .env.example .env
```

Edit `.env` and update the following settings:

```bash
# Flask Configuration
SECRET_KEY=your-secret-key-here-change-in-production
FLASK_ENV=development  # Change to 'production' in production

# Database Configuration (already configured for your setup)
DATABASE_NAME=dirlabas_db
DATABASE_USER=dirlabas_user
DATABASE_PASSWORD=dirlabas2025
DATABASE_HOST=localhost
DATABASE_PORT=5432
```

### Step 5: Initialize the Database

Run the initialization script to create tables and sample templates:

```bash
python init_db.py
```

This will:
- Create all necessary database tables
- Add sample landing page templates
- Set up the database schema

### Step 6: Create Upload Directory

```bash
mkdir -p uploads
```

### Step 7: Run the Application

```bash
python run.py
```

The application will be available at: `http://localhost:5000`

## Database Schema

The application creates the following tables in your existing `dirlabas_db` database:

### Core Tables

1. **lpg_templates** - Pre-built landing page templates
2. **lpg_pages** - User-created landing pages
3. **lpg_page_sections** - Sections within landing pages
4. **lpg_forms** - Forms for lead capture
5. **lpg_form_fields** - Fields within forms
6. **lpg_leads** - Captured leads
7. **lpg_images** - Uploaded images
8. **lpg_translations** - Multi-language translations

### Integration with Existing Tables

The application integrates with your existing `accounts_customuser` table for user authentication and management.

## Usage

### Creating a Landing Page

1. Log in to the system (integrate with your existing auth)
2. Go to **My Pages** → **Create New Page**
3. Enter page details:
   - Title
   - Description
   - Primary language
   - Choose a template (optional)
4. Click **Create Page**

### Building a Form

1. Go to **Forms** → **Create Form**
2. Enter form details
3. Add fields:
   - Text, Email, Phone, Textarea
   - Select, Radio, Checkbox
   - Custom validation rules
4. Assign form to a landing page

### Managing Leads

1. Go to **Leads** to view all captured leads
2. Filter by page, status, or search
3. Update lead status (new, contacted, qualified, converted, lost)
4. Add notes to leads
5. Export leads to CSV

### Multi-Language Support

The system supports automatic translation to:
- 🇬🇧 English (en)
- 🇫🇷 French (fr)
- 🇪🇸 Spanish (es)
- 🇸🇦 Arabic (ar)

When creating a page or form, check the "Auto-translate" option to automatically translate content to all supported languages.

### Admin Interface

Access the admin interface at `/admin` (requires admin/staff privileges):

- View system statistics
- Manage templates
- View all users and their pages
- Manage translations
- System settings

## API Endpoints

### Form Submission

```bash
POST /api/submit/<page_slug>
Content-Type: application/json

{
  "form_id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "language": "en"
}
```

### Get Page Data

```bash
GET /api/pages/<page_slug>?lang=en
```

### Upload Image

```bash
POST /api/upload
Content-Type: multipart/form-data

file: [image file]
user_id: [user id]
```

## Integration with Existing System

### User Authentication

The system is designed to integrate with your existing authentication system. The `app/utils.py` file contains a `get_user_from_session()` function that you should customize to work with your existing auth system.

Current implementation uses a simple session-based approach:

```python
def get_user_from_session():
    from flask import session
    if 'user_id' in session:
        # Query your accounts_customuser table
        ...
```

### Admin Hook for Your Existing Admin Panel

To integrate this service into your existing Flask admin panel, add the following blueprint registration:

```python
# In your existing admin Flask app
from app.admin import admin as lpg_admin_blueprint

app.register_blueprint(lpg_admin_blueprint, url_prefix='/lpg-admin')
```

## Configuration

### Supported Languages

Edit `config.py` to add or remove supported languages:

```python
SUPPORTED_LANGUAGES = ['en', 'fr', 'es', 'ar']
DEFAULT_LANGUAGE = 'en'
```

### Upload Settings

Configure upload limits in `config.py`:

```python
MAX_CONTENT_LENGTH = 16777216  # 16MB
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp', 'svg'}
```

## Development

### Project Structure

```
heliopoly/
├── app/
│   ├── __init__.py          # Application factory
│   ├── utils.py             # Utility functions
│   ├── main/                # Main blueprint (public pages)
│   ├── pages/               # Pages management
│   ├── forms/               # Forms management
│   ├── leads/               # Leads management
│   ├── admin/               # Admin interface
│   ├── api/                 # REST API
│   └── templates/           # HTML templates
├── models.py                # Database models
├── config.py                # Configuration
├── run.py                   # Application entry point
├── init_db.py               # Database initialization
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

### Database Migrations

For production use, it's recommended to use Flask-Migrate for database migrations:

```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

### Adding New Templates

1. Go to Admin → Templates → Create Template
2. Enter template details
3. Add HTML structure, CSS, and JavaScript
4. Save and activate

## Production Deployment

### 1. Update Environment

```bash
FLASK_ENV=production
SECRET_KEY=[generate-secure-random-key]
```

### 2. Use Production WSGI Server

Install Gunicorn:

```bash
pip install gunicorn
```

Run with Gunicorn:

```bash
gunicorn -w 4 -b 0.0.0.0:5000 run:app
```

### 3. Set Up Nginx (Optional)

Configure Nginx as a reverse proxy:

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /uploads {
        alias /path/to/heliopoly/uploads;
    }
}
```

### 4. Configure SSL

Use Let's Encrypt for free SSL certificates:

```bash
sudo certbot --nginx -d your-domain.com
```

## Troubleshooting

### Database Connection Error

Make sure PostgreSQL is running and credentials are correct:

```bash
psql -U dirlabas_user -d dirlabas_db -h localhost
```

### Import Errors

Make sure all dependencies are installed:

```bash
pip install -r requirements.txt
```

### Permission Issues with Uploads

Make sure the uploads directory is writable:

```bash
chmod 755 uploads
```

## Support

For issues and questions:
1. Check this README
2. Review the code comments
3. Check application logs

## License

Proprietary - All rights reserved

## Credits

Developed for the Heliopoly platform with integration for existing dirlabas_db database.
