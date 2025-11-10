# Deployment Guide - All About Morocco

Complete guide for deploying allaboutmorocco.com to production.

## 🚀 Deployment Options

### Option 1: DigitalOcean (Recommended)

**Monthly Cost: ~$25-50**

#### Backend Deployment

1. Create a Droplet (Ubuntu 22.04, $12/month)
2. Install dependencies:

\`\`\`bash
sudo apt update
sudo apt install python3-pip python3-venv postgresql nginx
\`\`\`

3. Clone and setup:

\`\`\`bash
cd /var/www
git clone your-repo allaboutmorocco
cd allaboutmorocco/backend

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn

# Setup database
sudo -u postgres createdb allaboutmorocco_db
sudo -u postgres psql
  CREATE USER morocco_user WITH PASSWORD 'secure-password';
  GRANT ALL PRIVILEGES ON DATABASE allaboutmorocco_db TO morocco_user;

# Configure environment
cp .env.example .env
nano .env  # Update with production values

# Run migrations and collect static
python manage.py migrate
python manage.py collectstatic
python scripts/generate_content.py
\`\`\`

4. Configure Gunicorn service:

\`\`\`bash
sudo nano /etc/systemd/system/morocco.service
\`\`\`

\`\`\`ini
[Unit]
Description=Morocco Django Application
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/var/www/allaboutmorocco/backend
Environment="PATH=/var/www/allaboutmorocco/backend/venv/bin"
ExecStart=/var/www/allaboutmorocco/backend/venv/bin/gunicorn \\
          --workers 3 \\
          --bind 127.0.0.1:8000 \\
          morocco_cms.wsgi:application

[Install]
WantedBy=multi-user.target
\`\`\`

5. Configure Nginx:

\`\`\`bash
sudo nano /etc/nginx/sites-available/allaboutmorocco
\`\`\`

\`\`\`nginx
server {
    listen 80;
    server_name allaboutmorocco.com www.allaboutmorocco.com;

    location /api/ {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /admin/ {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /media/ {
        alias /var/www/allaboutmorocco/backend/media/;
    }

    location /static/ {
        alias /var/www/allaboutmorocco/backend/staticfiles/;
    }

    location / {
        proxy_pass http://127.0.0.1:3000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
\`\`\`

6. Enable and start services:

\`\`\`bash
sudo ln -s /etc/nginx/sites-available/allaboutmorocco /etc/nginx/sites-enabled/
sudo systemctl start morocco
sudo systemctl enable morocco
sudo systemctl restart nginx
\`\`\`

7. Setup SSL with Let's Encrypt:

\`\`\`bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d allaboutmorocco.com -d www.allaboutmorocco.com
\`\`\`

#### Frontend Deployment

Option A: On same server
\`\`\`bash
cd /var/www/allaboutmorocco/frontend
npm install
npm run build
# Configure Nginx to serve from dist/
\`\`\`

Option B: Vercel (Recommended)
\`\`\`bash
npm install -g vercel
vercel login
vercel --prod
\`\`\`

### Option 2: AWS

**Monthly Cost: ~$30-100**

- EC2 instance for backend ($15-50)
- RDS PostgreSQL ($15-50)
- S3 + CloudFront for frontend ($5-20)

Similar setup to DigitalOcean but using AWS services.

### Option 3: Heroku

**Monthly Cost: ~$25**

Easy deployment but limited customization:

\`\`\`bash
# Backend
cd backend
heroku create allaboutmorocco-api
heroku addons:create heroku-postgresql:mini
git push heroku main

# Frontend
cd frontend
vercel --prod
\`\`\`

## 📝 Production Checklist

### Security

- [ ] Change SECRET_KEY in .env
- [ ] Set DEBUG=False
- [ ] Configure ALLOWED_HOSTS
- [ ] Setup HTTPS/SSL
- [ ] Use strong database passwords
- [ ] Enable firewall (ufw or security groups)
- [ ] Regular security updates
- [ ] Backup database regularly

### Performance

- [ ] Enable Redis caching
- [ ] Configure CDN for media files
- [ ] Enable Gzip compression
- [ ] Optimize database indexes
- [ ] Setup database connection pooling
- [ ] Monitor with tools (New Relic, Sentry)

### Database

\`\`\`bash
# Backup script
pg_dump -U morocco_user allaboutmorocco_db > backup_$(date +%Y%m%d).sql

# Restore
psql -U morocco_user allaboutmorocco_db < backup_20250110.sql
\`\`\`

### Environment Variables

Production .env file:

\`\`\`env
# Django
SECRET_KEY=your-very-long-random-secret-key
DEBUG=False
ALLOWED_HOSTS=allaboutmorocco.com,www.allaboutmorocco.com

# Database
DB_NAME=allaboutmorocco_db
DB_USER=morocco_user
DB_PASSWORD=your-secure-password
DB_HOST=your-db-host
DB_PORT=5432

# CORS
CORS_ALLOWED_ORIGINS=https://allaboutmorocco.com,https://www.allaboutmorocco.com
\`\`\`

## 🔧 Maintenance

### Update Content

\`\`\`bash
cd /var/www/allaboutmorocco
git pull
source backend/venv/bin/activate
python manage.py migrate
sudo systemctl restart morocco
\`\`\`

### Monitor Logs

\`\`\`bash
# Django logs
sudo journalctl -u morocco -f

# Nginx logs
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log
\`\`\`

### Database Backup Automation

\`\`\`bash
# Create backup script
sudo nano /usr/local/bin/backup-morocco-db.sh
\`\`\`

\`\`\`bash
#!/bin/bash
BACKUP_DIR="/var/backups/morocco"
DATE=$(date +%Y%m%d_%H%M%S)
mkdir -p $BACKUP_DIR
pg_dump -U morocco_user allaboutmorocco_db > $BACKUP_DIR/backup_$DATE.sql
find $BACKUP_DIR -mtime +7 -delete  # Keep 7 days
\`\`\`

\`\`\`bash
sudo chmod +x /usr/local/bin/backup-morocco-db.sh

# Add to crontab (daily at 2 AM)
sudo crontab -e
0 2 * * * /usr/local/bin/backup-morocco-db.sh
\`\`\`

## 📊 Performance Optimization

### Redis Setup

\`\`\`bash
sudo apt install redis-server
sudo systemctl enable redis
\`\`\`

Update settings.py to use Redis for caching.

### Database Optimization

\`\`\`sql
-- Add indexes for common queries
CREATE INDEX idx_articles_slug ON content_article(slug);
CREATE INDEX idx_cities_slug ON content_city(slug);
CREATE INDEX idx_articles_published ON content_article(status, publish_date);
\`\`\`

## 🌐 CDN Setup (Optional)

Use CloudFlare or AWS CloudFront for:
- Static files caching
- Image optimization
- DDoS protection
- Global content delivery

## 📱 Monitoring

Setup monitoring with:
- **Uptime**: UptimeRobot (free)
- **Errors**: Sentry (error tracking)
- **Performance**: New Relic or DataDog
- **Analytics**: Google Analytics

## 🔄 CI/CD (Optional)

Setup GitHub Actions for automatic deployment:

\`\`\`.github/workflows/deploy.yml
name: Deploy

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Deploy to server
        uses: appleboy/ssh-action@master
        with:
          host: ${{ secrets.HOST }}
          username: ${{ secrets.USERNAME }}
          key: ${{ secrets.SSH_KEY }}
          script: |
            cd /var/www/allaboutmorocco
            git pull
            sudo systemctl restart morocco
\`\`\`

## 💰 Cost Estimation

### Budget Option (~$25/month)
- DigitalOcean Droplet: $12
- Vercel (Frontend): Free
- CloudFlare CDN: Free
- Domain: ~$12/year

### Standard Option (~$50/month)
- DigitalOcean Droplet (2GB): $18
- Managed PostgreSQL: $15
- Vercel Pro: $20
- CloudFlare Pro: $20

### Enterprise Option (~$200/month)
- AWS EC2 (t3.large): $60
- RDS PostgreSQL: $50
- CloudFront CDN: $30
- Load Balancer: $20
- Backup/Monitoring: $40

## 🆘 Troubleshooting

### 502 Bad Gateway
- Check Gunicorn is running: `sudo systemctl status morocco`
- Check logs: `sudo journalctl -u morocco -n 50`

### Database Connection Error
- Verify PostgreSQL is running
- Check database credentials in .env
- Test connection: `psql -U morocco_user -d allaboutmorocco_db`

### Static Files Not Loading
- Run `python manage.py collectstatic`
- Check Nginx configuration
- Verify file permissions

---

**Your comprehensive Morocco website is ready for production!** 🚀

For questions or issues, refer to README.md or contact your development team.
