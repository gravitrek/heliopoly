# Integration Guide - Landing Page Generator

This guide explains how to integrate the Landing Page Generator (LPG) with your existing Flask application.

## Overview

The LPG is designed as a **modular Flask application** that can be:
1. Run as a **standalone service** (recommended)
2. Integrated into your **existing Flask admin panel**
3. Used via **REST API** from any application

## Option 1: Standalone Service (Recommended)

### Why Standalone?
- Independent deployment
- Separate process management
- No conflicts with existing code
- Easier updates and maintenance

### Setup

1. **Deploy on separate port/subdomain:**
   ```bash
   # Main app: your-domain.com
   # LPG: lpg.your-domain.com or your-domain.com:5001
   ```

2. **Nginx Configuration:**
   ```nginx
   # Main application
   server {
       listen 80;
       server_name your-domain.com;
       location / {
           proxy_pass http://127.0.0.1:5000;
       }
   }

   # Landing Page Generator
   server {
       listen 80;
       server_name lpg.your-domain.com;
       location / {
           proxy_pass http://127.0.0.1:5001;
       }
   }
   ```

3. **Share Authentication:**
   - Use same session storage (Redis recommended)
   - Share SECRET_KEY between applications
   - Use same cookie domain

## Option 2: Blueprint Integration

### Add LPG to Your Existing Admin

If you want LPG in your existing Flask app:

```python
# In your existing Flask app (e.g., app.py or __init__.py)

from app.admin import admin as lpg_admin_blueprint
from app.pages import pages as lpg_pages_blueprint
from app.forms import forms as lpg_forms_blueprint
from app.leads import leads as lpg_leads_blueprint
from app.api import api as lpg_api_blueprint

# Register blueprints with URL prefixes
app.register_blueprint(lpg_admin_blueprint, url_prefix='/lpg/admin')
app.register_blueprint(lpg_pages_blueprint, url_prefix='/lpg/pages')
app.register_blueprint(lpg_forms_blueprint, url_prefix='/lpg/forms')
app.register_blueprint(lpg_leads_blueprint, url_prefix='/lpg/leads')
app.register_blueprint(lpg_api_blueprint, url_prefix='/lpg/api')
```

### Shared Configuration

Create a shared config file:

```python
# shared_config.py
class SharedConfig:
    # Database (same database)
    SQLALCHEMY_DATABASE_URI = "postgresql://dirlabas_user:dirlabas2025@localhost/dirlabas_db"

    # Session
    SECRET_KEY = "your-shared-secret-key"
    SESSION_TYPE = "redis"  # Or filesystem, sqlalchemy, etc.

# In both apps
from shared_config import SharedConfig
app.config.from_object(SharedConfig)
```

## Option 3: REST API Integration

Use the LPG via REST API from any application (even non-Python):

### Authentication

Add API key authentication to `app/api/routes.py`:

```python
from functools import wraps
from flask import request, jsonify

def require_api_key(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        api_key = request.headers.get('X-API-Key')
        # Validate API key against database
        if not api_key or not validate_api_key(api_key):
            return jsonify({'error': 'Invalid API key'}), 401
        return f(*args, **kwargs)
    return decorated

@api.route('/submit/<slug>', methods=['POST'])
@require_api_key  # Add this decorator
def submit_form(slug):
    # ... existing code
```

### API Endpoints

```bash
# Submit form data
POST https://lpg.your-domain.com/api/submit/<page-slug>
Headers:
  X-API-Key: your-api-key
  Content-Type: application/json
Body:
  {
    "name": "John Doe",
    "email": "john@example.com",
    "language": "en"
  }

# Get page data
GET https://lpg.your-domain.com/api/pages/<page-slug>
Headers:
  X-API-Key: your-api-key

# Upload image
POST https://lpg.your-domain.com/api/upload
Headers:
  X-API-Key: your-api-key
Body: multipart/form-data
  file: [image]
  user_id: 123
```

## Authentication Integration

### Customize User Authentication

Edit `app/utils.py` to integrate with your auth system:

```python
def get_user_from_session():
    """Get user from your existing authentication system"""

    # Option 1: Flask-Login
    from flask_login import current_user
    if current_user.is_authenticated:
        return current_user

    # Option 2: JWT Token
    token = request.headers.get('Authorization')
    if token:
        user = decode_jwt_token(token)
        return user

    # Option 3: Session-based (current implementation)
    from flask import session
    if 'user_id' in session:
        from sqlalchemy import text
        result = db.session.execute(
            text("SELECT id, username, email FROM accounts_customuser WHERE id = :user_id"),
            {'user_id': session['user_id']}
        )
        return result.fetchone()

    return None
```

### Share Sessions Between Apps

#### Using Redis (Recommended)

```python
# Install: pip install redis flask-session

# In both applications
from flask_session import Session
import redis

app.config['SESSION_TYPE'] = 'redis'
app.config['SESSION_REDIS'] = redis.from_url('redis://localhost:6379')
app.config['SESSION_COOKIE_NAME'] = 'shared_session'
app.config['SESSION_COOKIE_DOMAIN'] = '.your-domain.com'  # Share across subdomains

Session(app)
```

#### Using Database

```python
app.config['SESSION_TYPE'] = 'sqlalchemy'
app.config['SESSION_SQLALCHEMY'] = db
app.config['SESSION_COOKIE_NAME'] = 'shared_session'
```

## Admin Navigation Integration

### Add LPG Link to Your Admin Menu

```html
<!-- In your existing admin template -->
<li class="nav-item">
    <a class="nav-link" href="{{ url_for('lpg_admin.index') }}">
        <i class="fas fa-rocket"></i> Landing Pages
    </a>
</li>
```

### Or Use iFrame

```html
<!-- In your admin panel -->
<iframe
    src="https://lpg.your-domain.com/admin"
    style="width: 100%; height: 100vh; border: none;">
</iframe>
```

## Database Considerations

### Tables

LPG creates these tables (they won't conflict with your existing tables):

```
lpg_templates
lpg_pages
lpg_page_sections
lpg_forms
lpg_form_fields
lpg_leads
lpg_images
lpg_translations
```

### Foreign Keys

The only foreign key to your existing tables:
```sql
lpg_pages.user_id → accounts_customuser.id
lpg_forms.user_id → accounts_customuser.id
lpg_leads.user_id → accounts_customuser.id
```

## Permission Management

### Check User Permissions

```python
def user_can_access_lpg(user):
    """Check if user has permission to access LPG"""

    # Option 1: Check user group
    return user.groups.filter(name='lpg_users').exists()

    # Option 2: Check user role
    return user.role in ['admin', 'marketer']

    # Option 3: Check custom permission
    return user.has_perm('lpg.can_create_pages')
```

### Add to Decorator

```python
def require_lpg_permission(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        user = get_user_from_session()
        if not user or not user_can_access_lpg(user):
            flash('You do not have permission to access this feature.', 'error')
            return redirect(url_for('main.index'))
        return f(*args, **kwargs)
    return decorated

# Use in routes
@pages.route('/create')
@require_lpg_permission
def create():
    # ...
```

## Multi-Tenancy Support

If you want to isolate data by organization:

### Add Organization Field

```python
# In models.py
class LandingPage(db.Model):
    # ... existing fields
    organization_id = db.Column(Integer, ForeignKey('organizations.id'))

# In routes, filter by organization
@pages.route('/')
def index():
    user = get_user_from_session()
    pages = LandingPage.query.filter_by(
        organization_id=user.organization_id
    ).all()
```

## Email Notifications

### Send Lead Notifications

```python
# Install: pip install flask-mail

from flask_mail import Mail, Message

mail = Mail(app)

def send_lead_notification(form, lead):
    """Send email notification when lead is captured"""
    if not form.notification_email:
        return

    msg = Message(
        subject=f'New Lead from {form.page.title}',
        sender=app.config['MAIL_DEFAULT_SENDER'],
        recipients=[form.notification_email]
    )

    msg.body = f"""
    New lead captured:

    Page: {form.page.title}
    Date: {lead.created_at}

    Data:
    {json.dumps(lead.data, indent=2)}
    """

    mail.send(msg)

# In app/api/routes.py, after saving lead:
send_lead_notification(form, lead)
```

## Webhook Integration

### Notify External Systems

```python
import requests

def send_webhook(webhook_url, lead_data):
    """Send lead data to external webhook"""
    try:
        response = requests.post(
            webhook_url,
            json=lead_data,
            timeout=10
        )
        return response.status_code == 200
    except:
        return False

# In PageForm model, add webhook_url field
# In app/api/routes.py, after saving lead:
if form.webhook_url:
    send_webhook(form.webhook_url, {
        'lead_id': lead.id,
        'page': page.title,
        'data': lead.data,
        'created_at': lead.created_at.isoformat()
    })
```

## Testing Integration

### 1. Test Standalone Deployment

```bash
# Terminal 1: Run your main app
python your_main_app.py

# Terminal 2: Run LPG
cd /home/user/heliopoly
python run.py --port=5001

# Test both are accessible
curl http://localhost:5000
curl http://localhost:5001
```

### 2. Test API Integration

```bash
# Submit a test lead
curl -X POST http://localhost:5001/api/submit/test-page \
  -H "Content-Type: application/json" \
  -d '{"name": "Test User", "email": "test@example.com"}'
```

### 3. Test Authentication Sharing

```python
# In your main app, create a test route
@app.route('/test-lpg-auth')
def test_lpg_auth():
    session['user_id'] = 1  # Set user ID
    return redirect('http://localhost:5001/pages')
    # Should be authenticated in LPG
```

## Production Checklist

Before deploying to production:

- [ ] Choose deployment strategy (standalone/integrated)
- [ ] Configure shared authentication
- [ ] Set up shared session storage (Redis)
- [ ] Configure database connection
- [ ] Set up email notifications (if needed)
- [ ] Configure webhooks (if needed)
- [ ] Test all API endpoints
- [ ] Set up monitoring
- [ ] Configure backups
- [ ] Document for your team

## Troubleshooting

### Issue: Sessions not shared

**Solution:** Make sure both apps use same:
- SECRET_KEY
- SESSION_COOKIE_NAME
- SESSION_COOKIE_DOMAIN
- Session storage (Redis/Database)

### Issue: Database connection errors

**Solution:** Check that both apps have same DATABASE_URI

### Issue: CORS errors with API

**Solution:** Add Flask-CORS:
```python
from flask_cors import CORS
CORS(app, origins=['https://your-main-app.com'])
```

## Need Help?

Check:
1. README.md - Main documentation
2. QUICKSTART.md - Quick setup guide
3. Code comments in source files

## Example Integration Code

Complete example in `examples/integration_example.py` (create this file if you need more specific examples).

---

That's it! Choose the integration method that best fits your architecture.
