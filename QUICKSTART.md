# Quick Start Guide - Landing Page Generator

Get up and running in 5 minutes!

## Step 1: Install Dependencies (1 minute)

```bash
cd /home/user/heliopoly
pip install -r requirements.txt
```

## Step 2: Configure Environment (30 seconds)

```bash
cp .env.example .env
```

The default configuration is already set up for your database:
- Database: dirlabas_db
- User: dirlabas_user
- Password: dirlabas2025
- Host: localhost

**Important:** Change the SECRET_KEY in production!

## Step 3: Initialize Database (30 seconds)

```bash
python init_db.py
```

This creates all tables and adds 3 sample templates.

## Step 4: Create Uploads Directory (10 seconds)

```bash
mkdir -p uploads
```

## Step 5: Run the Application (10 seconds)

```bash
python run.py
```

Visit: **http://localhost:5000**

## What's Next?

1. **Create a Landing Page**
   - Go to "My Pages" → "Create New Page"
   - Choose a template or start from scratch
   - Select your language (EN, FR, ES, AR)

2. **Build a Form**
   - Go to "Forms" → "Create Form"
   - Add fields (text, email, phone, etc.)
   - Customize validation rules

3. **Capture Leads**
   - Publish your page
   - Share the URL: `/p/your-page-slug`
   - View leads in the "Leads" section

4. **View Analytics**
   - Check conversion rates
   - Track page views
   - Export leads to CSV

## Default Features Available

✓ 3 Pre-built templates (Lead Capture, Product Launch, Webinar)
✓ Form builder with 8+ field types
✓ Multi-language support (EN, FR, ES, AR)
✓ Lead management system
✓ Analytics dashboard
✓ Admin interface
✓ REST API for integrations

## Need Help?

Check the full README.md for:
- Detailed documentation
- API endpoints
- Production deployment
- Integration guides
- Troubleshooting

## Common Tasks

### Add a New Template

```bash
# Go to: /admin/templates/create
# Or use the Admin interface
```

### Export Leads

```bash
# Go to: /leads → Click "Export CSV"
```

### Translate Content

When creating a page/form, check "Auto-translate" to automatically translate to all 4 languages.

### Integrate with Your Auth System

Edit `app/utils.py` → `get_user_from_session()` function to integrate with your existing authentication.

## Production Checklist

Before deploying to production:

- [ ] Change SECRET_KEY in .env
- [ ] Set FLASK_ENV=production
- [ ] Use Gunicorn or uWSGI
- [ ] Set up Nginx reverse proxy
- [ ] Configure SSL certificate
- [ ] Set up regular backups
- [ ] Configure logging
- [ ] Test form submissions
- [ ] Test multi-language features

## That's It!

You're ready to start creating high-converting landing pages! 🚀
