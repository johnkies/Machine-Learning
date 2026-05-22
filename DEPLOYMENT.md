# Deployment Guide

This guide covers deploying your Student Grade Prediction System to production.

## Table of Contents

1. [Pre-Deployment Checklist](#pre-deployment-checklist)
2. [Heroku Deployment](#heroku-deployment)
3. [AWS Deployment](#aws-deployment)
4. [DigitalOcean Deployment](#digitalocean-deployment)
5. [Local VPS Deployment](#local-vps-deployment)
6. [Docker Deployment](#docker-deployment)
7. [Security Hardening](#security-hardening)
8. [Monitoring & Maintenance](#monitoring--maintenance)

---

## Pre-Deployment Checklist

Before deploying to production, ensure you have:

```bash
□ Changed SECRET_KEY in settings.py
□ Set DEBUG = False
□ Updated ALLOWED_HOSTS with your domain
□ Collected static files
□ Tested the application thoroughly
□ Created database backups
□ Set up SSL/HTTPS certificate
□ Configured environment variables
□ Updated email settings
□ Set up logging
□ Created strong admin password
```

### Production Settings

Edit `grade_prediction/settings.py`:

```python
# Security Settings
DEBUG = False
SECRET_KEY = 'your-new-secret-key-here'  # Generate a new strong key
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']

# Database (change from SQLite for production)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_db_name',
        'USER': 'your_db_user',
        'PASSWORD': 'your_db_password',
        'HOST': 'your_db_host',
        'PORT': '5432',
    }
}

# SSL/Security
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_SECURITY_POLICY = {
    'default-src': ("'self'",),
}
```

---

## Heroku Deployment

### Step 1: Install Heroku CLI

Download from: https://devcenter.heroku.com/articles/heroku-cli

### Step 2: Create Heroku App

```bash
heroku login
heroku create your-app-name
```

### Step 3: Add PostgreSQL Database

```bash
heroku addons:create heroku-postgresql:hobby-dev
```

### Step 4: Create Procfile

```
web: gunicorn grade_prediction.wsgi
release: python manage.py migrate
worker: python manage.py qcluster
```

### Step 5: Create runtime.txt

```
python-3.9.17
```

### Step 6: Update requirements.txt (add for production)

```
gunicorn==21.2.0
psycopg2-binary==2.9.6
whitenoise==6.4.0
django-heroku==0.3.1
```

### Step 7: Deploy

```bash
git add .
git commit -m "Deploy to Heroku"
git push heroku main
```

### Step 8: Create Superuser

```bash
heroku run python manage.py createsuperuser
heroku run python ml_model/train_model.py
```

### Step 9: Access Your App

```
https://your-app-name.herokuapp.com/
```

---

## AWS Deployment

### Using Elastic Beanstalk

#### Step 1: Install AWS CLI

```bash
pip install awsebcli
eb init
```

#### Step 2: Create Application

```bash
eb create grade-prediction-env
```

#### Step 3: Configure Environment

```bash
eb setenv DEBUG=False
eb setenv SECRET_KEY=your-secret-key
```

#### Step 4: Deploy

```bash
git push heroku main
eb deploy
```

#### Step 5: Open Application

```bash
eb open
```

---

## DigitalOcean Deployment

### Using App Platform

1. **Connect GitHub Repository**
   - Go to DigitalOcean App Platform
   - Select your GitHub repository
   - Choose Django as app type

2. **Configure Environment**
   ```
   DEBUG=False
   SECRET_KEY=your-secret-key
   ALLOWED_HOSTS=your-domain.com
   ```

3. **Add PostgreSQL Database**
   - Add a managed PostgreSQL database
   - Set DATABASE_URL environment variable

4. **Deploy**
   - Click "Deploy"
   - Wait for deployment to complete

---

## Local VPS Deployment

### Using Ubuntu Server

#### Step 1: SSH into Server

```bash
ssh root@your_server_ip
```

#### Step 2: Update System

```bash
apt update && apt upgrade -y
apt install python3-pip python3-venv postgresql postgresql-contrib nginx -y
```

#### Step 3: Clone Repository

```bash
cd /home
git clone https://github.com/yourusername/student-grade-prediction.git
cd student-grade-prediction
```

#### Step 4: Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn
```

#### Step 5: Setup PostgreSQL Database

```bash
sudo -u postgres psql
CREATE DATABASE grade_prediction;
CREATE USER django_user WITH PASSWORD 'strong_password';
GRANT ALL PRIVILEGES ON DATABASE grade_prediction TO django_user;
\q
```

#### Step 6: Configure Django

Create `.env` file:

```
DEBUG=False
SECRET_KEY=your-secret-key
DATABASE_URL=postgresql://django_user:strong_password@localhost:5432/grade_prediction
ALLOWED_HOSTS=your-domain.com
```

#### Step 7: Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python ml_model/train_model.py
python manage.py collectstatic --noinput
```

#### Step 8: Configure Gunicorn

Create `/etc/systemd/system/gunicorn.service`:

```ini
[Unit]
Description=gunicorn daemon for grade prediction
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/home/student-grade-prediction
ExecStart=/home/student-grade-prediction/venv/bin/gunicorn \
    --workers 3 \
    --bind unix:/home/student-grade-prediction/gunicorn.sock \
    grade_prediction.wsgi:application

[Install]
WantedBy=multi-user.target
```

Enable service:

```bash
sudo systemctl daemon-reload
sudo systemctl enable gunicorn
sudo systemctl start gunicorn
```

#### Step 9: Configure Nginx

Create `/etc/nginx/sites-available/grade_prediction`:

```nginx
server {
    listen 80;
    server_name your-domain.com www.your-domain.com;

    location /static/ {
        alias /home/student-grade-prediction/staticfiles/;
    }

    location /media/ {
        alias /home/student-grade-prediction/media/;
    }

    location / {
        include proxy_params;
        proxy_pass http://unix:/home/student-grade-prediction/gunicorn.sock;
    }
}
```

Enable site:

```bash
sudo ln -s /etc/nginx/sites-available/grade_prediction /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

#### Step 10: Setup SSL Certificate (Let's Encrypt)

```bash
sudo apt install certbot python3-certbot-nginx -y
sudo certbot --nginx -d your-domain.com
```

---

## Docker Deployment

### Create Dockerfile

```dockerfile
FROM python:3.9-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install gunicorn

# Copy project
COPY . .

# Collect static files
RUN python manage.py collectstatic --noinput

# Expose port
EXPOSE 8000

# Run Gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "grade_prediction.wsgi:application"]
```

### Create docker-compose.yml

```yaml
version: '3.8'

services:
  db:
    image: postgres:13
    environment:
      POSTGRES_DB: grade_prediction
      POSTGRES_USER: django_user
      POSTGRES_PASSWORD: strong_password
    volumes:
      - postgres_data:/var/lib/postgresql/data

  web:
    build: .
    command: >
      sh -c "python manage.py migrate &&
             python manage.py createsuperuser --noinput ||true &&
             python ml_model/train_model.py &&
             gunicorn grade_prediction.wsgi:application --bind 0.0.0.0:8000"
    ports:
      - "8000:8000"
    environment:
      DEBUG: 'False'
      SECRET_KEY: 'your-secret-key'
      DATABASE_URL: postgresql://django_user:strong_password@db:5432/grade_prediction
    depends_on:
      - db
    volumes:
      - static_files:/app/staticfiles
      - media_files:/app/media

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - static_files:/app/staticfiles
      - media_files:/app/media
    depends_on:
      - web

volumes:
  postgres_data:
  static_files:
  media_files:
```

### Deploy

```bash
docker-compose up -d
```

---

## Security Hardening

### 1. Change Secret Key

Generate a new secret key:

```python
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

Update in settings.py.

### 2. Update Security Headers

```python
# settings.py
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
X_FRAME_OPTIONS = 'DENY'
SECURE_CONTENT_SECURITY_POLICY = {
    'default-src': ("'self'",),
}
```

### 3. Database Security

- Use strong passwords
- Limit database access to app server only
- Enable SSL connections
- Regular backups

### 4. Firewall Configuration

```bash
# UFW (Ubuntu)
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow 22/tcp    # SSH
sudo ufw allow 80/tcp    # HTTP
sudo ufw allow 443/tcp   # HTTPS
sudo ufw enable
```

### 5. Regular Updates

```bash
pip install --upgrade pip
pip list --outdated
pip install --upgrade package-name
```

---

## Monitoring & Maintenance

### Setup Logging

Create `grade_prediction/logging_config.py`:

```python
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'file': {
            'level': 'INFO',
            'class': 'logging.FileHandler',
            'filename': '/var/log/django/grade_prediction.log',
            'formatter': 'verbose',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file'],
            'level': 'INFO',
            'propagate': True,
        },
    },
}
```

### Monitoring Tools

1. **Uptime Monitoring**
   - UptimeRobot (free)
   - Pingdom

2. **Performance Monitoring**
   - New Relic
   - Sentry (error tracking)

3. **Log Management**
   - ELK Stack
   - Papertrail

4. **Database Backups**
   ```bash
   # PostgreSQL backup
   pg_dump grade_prediction > backup.sql
   
   # Restore
   psql grade_prediction < backup.sql
   ```

---

## Troubleshooting

### Issue: 502 Bad Gateway
- Check Gunicorn logs
- Verify database connection
- Check disk space

### Issue: Static Files Not Loading
```bash
python manage.py collectstatic --clear --noinput
```

### Issue: Database Connection Error
- Verify DATABASE_URL
- Check database is running
- Verify credentials

### Issue: High Memory Usage
- Adjust Gunicorn workers
- Monitor query performance
- Check for memory leaks

---

## Performance Optimization

1. **Enable Caching**
   ```python
   CACHES = {
       'default': {
           'BACKEND': 'django.core.cache.backends.redis.RedisCache',
           'LOCATION': 'redis://127.0.0.1:6379/1',
       }
   }
   ```

2. **Database Optimization**
   - Add indexes to frequently queried fields
   - Use query optimization
   - Implement pagination

3. **CDN for Static Files**
   - Use CloudFront or CloudFlare
   - Configure in settings.py

4. **Compression**
   ```python
   MIDDLEWARE = [
       'django.middleware.gzip.GZipMiddleware',
   ]
   ```

---

**Happy Deploying! 🚀**
