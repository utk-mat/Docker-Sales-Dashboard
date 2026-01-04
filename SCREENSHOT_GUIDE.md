# Screenshot Guide - Ready for Capture! ✅

## 🎉 Status: Everything is Working!

All containers are running and the application is fully functional. Here's what to capture:

## 📸 Screenshots to Take

### 1. Running Container List
**Command:**
```bash
docker ps
```

**Expected Output:**
```
CONTAINER ID   IMAGE                    STATUS                    PORTS
[ID]          week6_docker-flask-app   Up X minutes (healthy)    0.0.0.0:5001->5000/tcp
[ID]          postgres:15-alpine        Up X minutes (healthy)    0.0.0.0:5432->5432/tcp
```

**What to capture:**
- Both containers showing as "Up" and "healthy"
- Port mappings visible
- Container names: `amazon_sales_app` and `amazon_sales_postgres`

---

### 2. Build Logs (if needed)
**Command:**
```bash
docker-compose build
```

**What to capture:**
- Build steps showing Python installation
- Dependencies being installed
- CSV file being copied
- "Successfully built" message

---

### 3. Application Logs (ETL Process)
**Command:**
```bash
docker-compose logs flask-app
```

**Expected Output:**
```
amazon_sales_app  | 🚀 Starting Amazon Sales Analytics ETL App...
amazon_sales_app  | ✓ Database connection established
amazon_sales_app  | ✓ Database table created/verified
amazon_sales_app  | 📊 Starting ETL process...
amazon_sales_app  |   → Extracting data from CSV...
amazon_sales_app  |   ✓ Loaded 128975 rows from CSV
amazon_sales_app  |   → Transforming data...
amazon_sales_app  |   ✓ Transformed 128975 valid rows
amazon_sales_app  |   → Loading data into PostgreSQL...
amazon_sales_app  |   ✓ Loaded 128975 rows into database
amazon_sales_app  | ✓ ETL process completed successfully
amazon_sales_app  |  * Running on http://0.0.0.0:5000
```

**What to capture:**
- ETL process steps
- Success messages with checkmarks
- Row counts (128,975 rows)
- Flask server starting

---

### 4. Browser View - Dashboard
**URL:** `http://localhost:5001`

**What to capture:**
- Dashboard homepage with header "Amazon Sales Analytics Dashboard"
- Statistics cards showing:
  - Total Orders: 128,975
  - Total Revenue: ~INR amount
  - Average Order Value: ~INR amount
- Charts:
  - Orders by Status (doughnut chart)
  - Top Categories by Revenue (bar chart)
  - Top States by Revenue (bar chart)
  - Sales Trend Over Time (line chart)
- Category breakdown table

**Screenshot Tips:**
- Take full page screenshot
- Show all charts visible
- Ensure data is displayed (not loading)

---

### 5. Health Check Endpoint
**Command:**
```bash
curl http://localhost:5001/health
```

**Expected Output:**
```json
{
    "status": "healthy",
    "database": "connected"
}
```

**What to capture:**
- Terminal showing the curl command
- JSON response showing healthy status

---

### 6. API Stats Endpoint (Optional)
**Command:**
```bash
curl http://localhost:5001/api/stats | python3 -m json.tool
```

**What to capture:**
- JSON response with statistics
- Shows total_orders, total_revenue, avg_order_value
- Status breakdown, top categories, top states

---

### 7. Database Verification (Optional)
**Command:**
```bash
docker exec amazon_sales_postgres psql -U postgres -d amazon_sales -c "SELECT COUNT(*) FROM amazon_sales;"
```

**Expected Output:**
```
 total_records 
---------------
        128975
(1 row)
```

**What to capture:**
- Terminal showing database query
- Row count matching CSV data

---

## ✅ Verification Checklist

Before taking screenshots, verify:

- [x] Both containers are running (`docker ps`)
- [x] Containers show as "healthy"
- [x] ETL process completed (128,975 rows loaded)
- [x] Dashboard accessible at http://localhost:5001
- [x] Health endpoint returns `{"status": "healthy"}`
- [x] Charts and data visible on dashboard

## 🎯 Current Status

✅ **All systems operational!**

- **Database**: PostgreSQL running, 128,975 records loaded
- **Application**: Flask app running on port 5001
- **ETL**: Completed successfully
- **API**: All endpoints responding
- **Dashboard**: Fully functional with charts

## 📝 Quick Commands Reference

```bash
# View running containers
docker ps

# View application logs
docker-compose logs flask-app

# View all logs
docker-compose logs

# Test health endpoint
curl http://localhost:5001/health

# Test stats endpoint
curl http://localhost:5001/api/stats

# Stop containers
docker-compose down

# Restart containers
docker-compose up -d
```

---

**Ready for screenshots! 🚀**

