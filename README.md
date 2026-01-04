# Amazon Sales Analytics - Containerized ETL Application

This project demonstrates a containerized ETL (Extract, Transform, Load) application for analyzing Amazon sales data. The application uses Flask for the web interface, PostgreSQL for data storage, and Docker for containerization.

## 📋 Table of Contents

- [Project Overview](#project-overview)
- [Architecture](#architecture)
- [Prerequisites](#prerequisites)
- [Quick Start](#quick-start)
- [Project Structure](#project-structure)
- [Features](#features)
- [API Endpoints](#api-endpoints)
- [Containers vs Virtual Machines](#containers-vs-virtual-machines)
- [Screenshots & Demo](#screenshots--demo)

## 🎯 Project Overview

This application performs the following ETL operations:

1. **Extract**: Reads Amazon sales data from CSV file
2. **Transform**: Cleans and processes the data (date parsing, type conversion, data validation)
3. **Load**: Stores processed data into PostgreSQL database
4. **Analytics**: Provides real-time analytics dashboard with visualizations

## 🏗️ Architecture

```
┌─────────────────┐
│   Flask App     │  ← Web Interface (Port 5000)
│   (ETL Engine)   │
└────────┬────────┘
         │
         │ SQL Queries
         │
┌────────▼────────┐
│   PostgreSQL    │  ← Database (Port 5432)
│   (Data Store)  │
└─────────────────┘
```

## 📦 Prerequisites

- Docker (version 20.10 or higher)
- Docker Compose (version 2.0 or higher)
- At least 2GB of free disk space
- At least 2GB of RAM

## 🚀 Quick Start

### Step 1: Clone/Navigate to the Project Directory

```bash
cd Week6_Docker
```

### Step 2: Build and Start Containers

```bash
docker-compose up --build
```

This command will:
- Build the Flask application image
- Pull the PostgreSQL image
- Start both containers
- Initialize the database
- Load data from CSV into PostgreSQL

### Step 3: Access the Application

Once the containers are running, open your browser and navigate to:

```
http://localhost:5001
```

**Note**: If port 5000 is already in use, the application will run on port 5001. Check the output of `docker ps` to see the actual port mapping.

You should see the Amazon Sales Analytics Dashboard with:
- Total orders, revenue, and average order value
- Charts showing orders by status, top categories, top states
- Sales trend over time
- Detailed category breakdown table

### Step 4: Check Container Status

In a new terminal, run:

```bash
docker ps
```

You should see both containers running:
- `amazon_sales_app` (Flask application)
- `amazon_sales_postgres` (PostgreSQL database)

### Step 5: View Logs

To view application logs:

```bash
docker-compose logs -f flask-app
```

To view database logs:

```bash
docker-compose logs -f postgres
```

### Step 6: Stop the Application

To stop all containers:

```bash
docker-compose down
```

To stop and remove volumes (this will delete the database data):

```bash
docker-compose down -v
```

## 📁 Project Structure

```
Week6_Docker/
├── app.py                          # Main Flask application
├── Dockerfile                      # Docker image definition
├── docker-compose.yml              # Multi-container orchestration
├── requirements.txt                # Python dependencies
├── .dockerignore                   # Files to exclude from Docker build
├── Amazon Sale Report(in).csv      # Source data file
├── templates/
│   └── index.html                  # Dashboard HTML template
└── README.md                       # This file
```

## ✨ Features

- **ETL Pipeline**: Automated Extract, Transform, Load process
- **Real-time Analytics**: Live dashboard with interactive charts
- **Data Visualization**: 
  - Orders by status (doughnut chart)
  - Top categories by revenue (bar chart)
  - Top states by revenue (bar chart)
  - Sales trend over time (line chart)
- **Database Integration**: PostgreSQL for reliable data storage
- **Health Checks**: Built-in health monitoring endpoints
- **Containerized**: Fully containerized with Docker

## 🔌 API Endpoints

### `GET /`
Main dashboard page with analytics visualization.

### `GET /api/stats`
Returns overall statistics:
```json
{
  "total_orders": 128957,
  "total_revenue": 12345678.90,
  "avg_order_value": 95.75,
  "status_breakdown": [...],
  "top_categories": [...],
  "top_states": [...]
}
```

### `GET /api/sales-by-date`
Returns sales aggregated by date:
```json
[
  {
    "date": "2022-04-30",
    "orders": 150,
    "revenue": 15000.00
  },
  ...
]
```

### `GET /health`
Health check endpoint:
```json
{
  "status": "healthy",
  "database": "connected"
}
```

## 🐳 Containers vs Virtual Machines

### What is a Container?

A **container** is a lightweight, standalone, executable package that includes everything needed to run an application: code, runtime, system tools, libraries, and settings. Containers share the host operating system's kernel but run in isolated user spaces.

### What is a Virtual Machine?

A **Virtual Machine (VM)** is a complete emulation of a physical computer. It includes a full operating system (guest OS) running on top of a hypervisor, which manages the virtual hardware and provides isolation from the host system.

### Key Differences

| Aspect | Containers | Virtual Machines |
|--------|-----------|------------------|
| **Isolation** | Process-level isolation | Full OS-level isolation |
| **OS** | Shares host OS kernel | Each VM has its own OS |
| **Size** | Lightweight (MBs) | Heavy (GBs) |
| **Startup Time** | Seconds | Minutes |
| **Resource Usage** | Low overhead | High overhead |
| **Portability** | Highly portable | Less portable |
| **Security** | Good (process isolation) | Excellent (full isolation) |
| **Use Cases** | Microservices, apps | Legacy apps, full OS needs |

### Visual Comparison

```
Virtual Machine Architecture:
┌─────────────────────────────────────┐
│         Application A               │
│         Guest OS (Linux)            │
├─────────────────────────────────────┤
│         Application B               │
│         Guest OS (Windows)          │
├─────────────────────────────────────┤
│              Hypervisor             │
├─────────────────────────────────────┤
│         Host Operating System       │
└─────────────────────────────────────┘

Container Architecture:
┌─────────────────────────────────────┐
│    Container A    │    Container B   │
│    (App + Libs)   │   (App + Libs)   │
├─────────────────────────────────────┤
│         Container Runtime            │
│         (Docker Engine)              │
├─────────────────────────────────────┤
│         Host Operating System        │
└─────────────────────────────────────┘
```

### Why Use Containers?

1. **Efficiency**: Containers use fewer resources than VMs
2. **Speed**: Start in seconds vs minutes for VMs
3. **Consistency**: "Works on my machine" problem solved
4. **Scalability**: Easy to scale up/down
5. **DevOps**: Simplifies CI/CD pipelines
6. **Microservices**: Perfect for microservices architecture

### When to Use VMs?

1. **Full OS Requirements**: Need different OS than host
2. **Legacy Applications**: Apps requiring specific OS versions
3. **Strong Isolation**: Need complete isolation for security
4. **Resource-Heavy Apps**: Applications that need dedicated resources

### In This Project

We use **Docker containers** because:
- ✅ We only need to run Python applications (Flask + PostgreSQL)
- ✅ We want fast startup and efficient resource usage
- ✅ We need consistency across development and production
- ✅ We want easy deployment and scaling
- ✅ Process-level isolation is sufficient for our use case

## 📸 Screenshots & Demo

### Building the Containers

```bash
$ docker-compose build
```

Expected output:
```
Building flask-app...
Step 1/10 : FROM python:3.11-slim
...
Successfully built abc123def456
Successfully tagged week6_docker_flask-app:latest
```

### Running Containers

```bash
$ docker-compose up
```

Expected output:
```
Creating network "week6_docker_analytics_network" ...
Creating volume "week6_docker_postgres_data" ...
Creating amazon_sales_postgres ... done
Creating amazon_sales_app      ... done
Attaching to amazon_sales_postgres, amazon_sales_app
...
🚀 Starting Amazon Sales Analytics ETL App...
✓ Database connection established
✓ Database table created/verified
📊 Starting ETL process...
  → Extracting data from CSV...
  ✓ Loaded 128957 rows from CSV
  → Transforming data...
  ✓ Transformed 128957 valid rows
  → Loading data into PostgreSQL...
  ✓ Loaded 128957 rows into database
✓ ETL process completed successfully
 * Running on http://0.0.0.0:5000
```

### Checking Running Containers

```bash
$ docker ps
```

Expected output:
```
CONTAINER ID   IMAGE                        STATUS          PORTS                    NAMES
abc123def456   week6_docker_flask-app       Up 2 minutes    0.0.0.0:5000->5000/tcp   amazon_sales_app
xyz789ghi012   postgres:15-alpine           Up 2 minutes    0.0.0.0:5432->5432/tcp   amazon_sales_postgres
```

### Viewing Container Logs

```bash
$ docker-compose logs flask-app
```

### Accessing the Dashboard

Open your browser and navigate to `http://localhost:5000` to see:
- Interactive analytics dashboard
- Real-time charts and visualizations
- Sales statistics and breakdowns

## 🔧 Troubleshooting

### Port Already in Use

If port 5000 or 5432 is already in use, modify the ports in `docker-compose.yml`:

```yaml
ports:
  - "5001:5000"  # Change 5000 to 5001
```

### Database Connection Issues

If the app can't connect to the database:
1. Check if PostgreSQL container is running: `docker ps`
2. Check database logs: `docker-compose logs postgres`
3. Ensure the app waits for the database (already configured with `depends_on`)

### Data Not Loading

If data doesn't appear:
1. Check application logs: `docker-compose logs flask-app`
2. Verify CSV file exists: `docker exec amazon_sales_app ls -la /app/data/`
3. Check database: `docker exec -it amazon_sales_postgres psql -U postgres -d amazon_sales -c "SELECT COUNT(*) FROM amazon_sales;"`

## 📝 Notes

- The ETL process runs automatically when the Flask app starts
- Data is persisted in a Docker volume (`postgres_data`)
- The dashboard auto-refreshes every 30 seconds
- Health checks are configured for both containers

## 🎓 Learning Outcomes

By completing this project, you will understand:
- How to containerize Python applications with Docker
- How to use Docker Compose for multi-container applications
- ETL pipeline implementation
- Database integration in containerized environments
- The differences between containers and virtual machines

## 📄 License

This project is for educational purposes.

---

**Happy Containerizing! 🐳**

