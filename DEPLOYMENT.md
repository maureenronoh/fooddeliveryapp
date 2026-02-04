# 🚀 Deployment Guide

This guide covers how to deploy the Food Delivery App to various platforms.

## 📋 Prerequisites

- GitHub account
- Domain name (optional)
- Deployment platform account (Vercel, Netlify, Heroku, etc.)

## 🌐 Frontend Deployment

### Vercel (Recommended)

1. **Connect to GitHub**:
   - Go to [vercel.com](https://vercel.com)
   - Sign up/login with GitHub
   - Click "New Project"
   - Import your repository

2. **Configure Build Settings**:
   - Framework Preset: `Create React App`
   - Root Directory: `frontend`
   - Build Command: `npm run build`
   - Output Directory: `build`

3. **Environment Variables**:
   ```
   REACT_APP_API_URL=https://your-backend-url.com
   ```

4. **Deploy**: Click "Deploy" and your frontend will be live!

### Netlify

1. **Connect Repository**:
   - Go to [netlify.com](https://netlify.com)
   - Click "New site from Git"
   - Choose GitHub and select your repository

2. **Build Settings**:
   - Base directory: `frontend`
   - Build command: `npm run build`
   - Publish directory: `frontend/build`

3. **Environment Variables**:
   - Go to Site settings > Environment variables
   - Add `REACT_APP_API_URL=https://your-backend-url.com`

## 🔧 Backend Deployment

### Railway (Recommended)

1. **Connect to GitHub**:
   - Go to [railway.app](https://railway.app)
   - Sign up with GitHub
   - Click "New Project" > "Deploy from GitHub repo"

2. **Configure Service**:
   - Root directory: `backend`
   - Start command: `python main.py`

3. **Environment Variables**:
   ```
   SECRET_KEY=your-super-secret-key-here
   CORS_ORIGINS=https://your-frontend-url.com
   PORT=8000
   ```

4. **Custom Domain** (optional):
   - Go to Settings > Domains
   - Add your custom domain

### Heroku

1. **Install Heroku CLI** and login:
   ```bash
   heroku login
   ```

2. **Create Heroku app**:
   ```bash
   cd backend
   heroku create your-app-name
   ```

3. **Add Procfile**:
   ```bash
   echo "web: uvicorn main:app --host 0.0.0.0 --port \$PORT" > Procfile
   ```

4. **Set environment variables**:
   ```bash
   heroku config:set SECRET_KEY=your-secret-key
   heroku config:set CORS_ORIGINS=https://your-frontend-url.com
   ```

5. **Deploy**:
   ```bash
   git add .
   git commit -m "Deploy to Heroku"
   git push heroku main
   ```

### DigitalOcean App Platform

1. **Create App**:
   - Go to DigitalOcean > Apps
   - Create new app from GitHub

2. **Configure Service**:
   - Source: `backend/`
   - Run Command: `python main.py`
   - HTTP Port: `8000`

3. **Environment Variables**:
   - Add all required environment variables

## 🔒 Environment Variables

### Backend (.env)
```bash
SECRET_KEY=your-super-secret-jwt-key-change-this
CORS_ORIGINS=https://your-frontend-domain.com,http://localhost:3000
DATABASE_URL=your-database-url-if-using-database
DEBUG=False
```

### Frontend (.env)
```bash
REACT_APP_API_URL=https://your-backend-domain.com
REACT_APP_ENVIRONMENT=production
```

## 🗄️ Database Setup (Optional)

For production, consider using a proper database:

### PostgreSQL (Recommended)
```python
# Add to requirements.txt
psycopg2-binary==2.9.7
sqlalchemy==2.0.21

# Update main.py to use PostgreSQL
from sqlalchemy import create_engine
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)
```

### MongoDB
```python
# Add to requirements.txt
pymongo==4.5.0

# Update main.py to use MongoDB
from pymongo import MongoClient
MONGODB_URL = os.getenv("MONGODB_URL")
client = MongoClient(MONGODB_URL)
```

## 🔧 Production Optimizations

### Backend
- Use environment variables for all secrets
- Enable HTTPS only
- Add rate limiting
- Implement proper logging
- Use a production WSGI server (Gunicorn)

### Frontend
- Optimize images and assets
- Enable gzip compression
- Use CDN for static assets
- Implement service workers for caching
- Add error boundaries

## 📊 Monitoring

### Backend Monitoring
- Use services like Sentry for error tracking
- Monitor API response times
- Set up health checks

### Frontend Monitoring
- Google Analytics for user tracking
- Performance monitoring with Web Vitals
- Error tracking with Sentry

## 🔄 CI/CD Pipeline

Create `.github/workflows/deploy.yml`:

```yaml
name: Deploy

on:
  push:
    branches: [ main ]

jobs:
  deploy-frontend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Deploy to Vercel
        uses: amondnet/vercel-action@v20
        with:
          vercel-token: ${{ secrets.VERCEL_TOKEN }}
          vercel-org-id: ${{ secrets.ORG_ID }}
          vercel-project-id: ${{ secrets.PROJECT_ID }}
          working-directory: ./frontend

  deploy-backend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Deploy to Railway
        uses: bervProject/railway-deploy@v1.2.0
        with:
          railway_token: ${{ secrets.RAILWAY_TOKEN }}
          service: "backend"
```

## 🌍 Custom Domain Setup

1. **Purchase domain** from registrar (Namecheap, GoDaddy, etc.)
2. **Configure DNS**:
   - Frontend: Point to Vercel/Netlify
   - Backend: Point to Railway/Heroku
3. **Enable HTTPS** (usually automatic)
4. **Update CORS settings** in backend

## 🚨 Troubleshooting

### Common Issues
- **CORS errors**: Check CORS_ORIGINS environment variable
- **Build failures**: Verify Node.js/Python versions
- **Environment variables**: Ensure all required vars are set
- **Database connections**: Check connection strings and credentials

### Logs
- **Vercel**: Check function logs in dashboard
- **Railway**: View logs in project dashboard
- **Heroku**: Use `heroku logs --tail`

## 📞 Support

If you encounter issues:
1. Check the logs first
2. Verify environment variables
3. Test locally with production settings
4. Open an issue on GitHub

Happy deploying! 🎉