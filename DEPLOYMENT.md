# Deployment Guide

This guide will help you deploy both the frontend and backend of your SensAI application.

## Prerequisites

1. **GitHub Account**: Make sure your code is pushed to GitHub
2. **Railway Account**: For backend deployment (free tier available)
3. **Vercel Account**: For frontend deployment (free tier available)
4. **Database**: PostgreSQL database (Railway, Supabase, or Neon)

## Backend Deployment (Railway)

### 1. Set up Railway Account
1. Go to [Railway.app](https://railway.app)
2. Sign up with your GitHub account
3. Create a new project

### 2. Deploy Backend
1. In Railway dashboard, click "Deploy from GitHub repo"
2. Select your backend repository
3. Railway will automatically detect it's a Python project
4. Add environment variables:
   ```
   OPENAI_API_KEY=your_openai_api_key
   GOOGLE_CLIENT_ID=your_google_client_id
   GOOGLE_CLIENT_SECRET=your_google_client_secret
   DATABASE_URL=your_database_url
   ```

### 3. Set up Database
1. In Railway dashboard, add a PostgreSQL database
2. Copy the database URL to your environment variables
3. The database will be automatically connected to your backend

### 4. Configure GitHub Secrets
1. Go to your GitHub repository settings
2. Navigate to Secrets and Variables > Actions
3. Add the following secrets:
   - `RAILWAY_TOKEN`: Get this from Railway dashboard

## Frontend Deployment (Vercel)

### 1. Set up Vercel Account
1. Go to [Vercel.com](https://vercel.com)
2. Sign up with your GitHub account
3. Import your frontend repository

### 2. Configure Environment Variables
In Vercel dashboard, add these environment variables:
```
NEXTAUTH_URL=https://your-frontend-domain.vercel.app
NEXTAUTH_SECRET=your_nextauth_secret
GOOGLE_CLIENT_ID=your_google_client_id
GOOGLE_CLIENT_SECRET=your_google_client_secret
NEXT_PUBLIC_API_URL=https://your-backend-domain.railway.app
```

### 3. Configure GitHub Secrets
1. Go to your GitHub repository settings
2. Navigate to Secrets and Variables > Actions
3. Add the following secrets:
   - `VERCEL_TOKEN`: Get this from Vercel dashboard
   - `VERCEL_ORG_ID`: Get this from Vercel dashboard
   - `VERCEL_PROJECT_ID`: Get this from Vercel dashboard

## Environment Variables Reference

### Backend (Railway)
```
OPENAI_API_KEY=sk-...
GOOGLE_CLIENT_ID=your_google_client_id
GOOGLE_CLIENT_SECRET=your_google_client_secret
DATABASE_URL=postgresql://...
S3_BUCKET_NAME=your_s3_bucket (optional)
S3_FOLDER_NAME=your_s3_folder (optional)
BUGSNAG_API_KEY=your_bugsnag_key (optional)
ENV=production
```

### Frontend (Vercel)
```
NEXTAUTH_URL=https://your-frontend-domain.vercel.app
NEXTAUTH_SECRET=your_nextauth_secret
GOOGLE_CLIENT_ID=your_google_client_id
GOOGLE_CLIENT_SECRET=your_google_client_secret
NEXT_PUBLIC_API_URL=https://your-backend-domain.railway.app
```

## Deployment Steps

### 1. Push Code to GitHub
```bash
# Backend
cd sensai-ai
git add .
git commit -m "feat: prepare for deployment"
git push origin main

# Frontend
cd sensai-frontend
git add .
git commit -m "feat: prepare for deployment"
git push origin main
```

### 2. Set up Railway Backend
1. Follow the Railway setup steps above
2. Wait for deployment to complete
3. Copy the backend URL

### 3. Set up Vercel Frontend
1. Follow the Vercel setup steps above
2. Update the `NEXT_PUBLIC_API_URL` with your backend URL
3. Redeploy the frontend

### 4. Test the Deployment
1. Visit your frontend URL
2. Test authentication
3. Test API calls to backend
4. Check logs in both Railway and Vercel dashboards

## Troubleshooting

### Common Issues

1. **CORS Errors**: Make sure your backend CORS settings allow your frontend domain
2. **Database Connection**: Check your DATABASE_URL in Railway
3. **Environment Variables**: Ensure all required variables are set in both platforms
4. **Build Errors**: Check the build logs in Vercel dashboard

### Useful Commands

```bash
# Check Railway logs
railway logs

# Check Vercel logs
vercel logs

# Test backend locally
cd sensai-ai
uvicorn src.api.main:app --reload

# Test frontend locally
cd sensai-frontend
npm run dev
```

## Monitoring

1. **Railway Dashboard**: Monitor backend performance and logs
2. **Vercel Dashboard**: Monitor frontend performance and analytics
3. **GitHub Actions**: Monitor CI/CD pipeline
4. **Database**: Monitor database performance and connections

## Security Considerations

1. **Environment Variables**: Never commit sensitive data to GitHub
2. **CORS**: Configure CORS properly for production
3. **HTTPS**: Both Railway and Vercel provide HTTPS by default
4. **Database**: Use connection pooling and proper indexing
5. **API Keys**: Rotate API keys regularly

## Cost Optimization

1. **Railway**: Free tier includes 500 hours/month
2. **Vercel**: Free tier includes unlimited deployments
3. **Database**: Consider using Supabase or Neon for free PostgreSQL
4. **Monitoring**: Use free tiers of monitoring services

## Next Steps

1. Set up custom domain names
2. Configure monitoring and alerting
3. Set up backup strategies
4. Implement CI/CD best practices
5. Add performance monitoring
