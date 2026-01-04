# Quick Start Guide

## 🚀 Get Started in 3 Steps

### 1. Build and Start Containers

```bash
docker-compose up --build
```

Wait for the ETL process to complete. You'll see:
```
✓ ETL process completed successfully
 * Running on http://0.0.0.0:5000
```

### 2. Open Dashboard

Open your browser and go to:
```
http://localhost:5000
```

### 3. View Analytics

The dashboard will show:
- Total orders, revenue, and average order value
- Interactive charts and visualizations
- Real-time data from PostgreSQL

## 📊 Useful Commands

### View Running Containers
```bash
docker ps
```

### View Logs
```bash
docker-compose logs -f flask-app
```

### Stop Containers
```bash
docker-compose down
```

### Rebuild After Changes
```bash
docker-compose up --build --force-recreate
```

### Access Database
```bash
docker exec -it amazon_sales_postgres psql -U postgres -d amazon_sales
```

### Check Health
```bash
curl http://localhost:5000/health
```

## 🐛 Troubleshooting

**Port already in use?**
- Change ports in `docker-compose.yml`

**Database connection error?**
- Wait a few seconds for PostgreSQL to start
- Check logs: `docker-compose logs postgres`

**Data not showing?**
- Check app logs: `docker-compose logs flask-app`
- Verify CSV file exists in container

