"""
Flask ETL/Analytics Application for Amazon Sales Data
This app performs Extract, Transform, Load operations on Amazon sales data
and provides analytics through a web interface.
"""

import os
import pandas as pd
from flask import Flask, render_template, jsonify
from sqlalchemy import create_engine, text
from sqlalchemy.exc import OperationalError
import time

app = Flask(__name__)

# Database configuration
DB_HOST = os.getenv('DB_HOST', 'postgres')
DB_PORT = os.getenv('DB_PORT', '5432')
DB_NAME = os.getenv('DB_NAME', 'amazon_sales')
DB_USER = os.getenv('DB_USER', 'postgres')
DB_PASSWORD = os.getenv('DB_PASSWORD', 'postgres')

DATABASE_URL = f'postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}'

# Global database engine
engine = None


def init_db():
    """Initialize database connection and create tables if they don't exist."""
    global engine
    max_retries = 5
    retry_delay = 2
    
    for attempt in range(max_retries):
        try:
            engine = create_engine(DATABASE_URL)
            # Test connection
            with engine.connect() as conn:
                conn.execute(text("SELECT 1"))
            print("✓ Database connection established")
            
            # Create table if it doesn't exist
            create_table_query = """
            CREATE TABLE IF NOT EXISTS amazon_sales (
                id SERIAL PRIMARY KEY,
                order_id VARCHAR(255),
                date DATE,
                status VARCHAR(100),
                fulfilment VARCHAR(50),
                sales_channel VARCHAR(100),
                style VARCHAR(100),
                sku VARCHAR(255),
                category VARCHAR(100),
                size VARCHAR(50),
                asin VARCHAR(50),
                courier_status VARCHAR(100),
                qty INTEGER,
                currency VARCHAR(10),
                amount DECIMAL(10, 2),
                ship_city VARCHAR(100),
                ship_state VARCHAR(100),
                ship_postal_code VARCHAR(20),
                ship_country VARCHAR(10),
                b2b BOOLEAN,
                fulfilled_by VARCHAR(100),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            """
            
            with engine.begin() as conn:
                conn.execute(text(create_table_query))
            print("✓ Database table created/verified")
            return True
            
        except OperationalError as e:
            if attempt < max_retries - 1:
                print(f"Database not ready, retrying in {retry_delay} seconds... (Attempt {attempt + 1}/{max_retries})")
                time.sleep(retry_delay)
            else:
                print(f"✗ Failed to connect to database: {e}")
                return False
        except Exception as e:
            print(f"✗ Error initializing database: {e}")
            return False
    
    return False


def load_data_to_db():
    """ETL: Extract data from CSV, Transform it, and Load into PostgreSQL."""
    csv_path = '/app/data/Amazon Sale Report(in).csv'
    
    if not os.path.exists(csv_path):
        print(f"✗ CSV file not found at {csv_path}")
        return False
    
    try:
        print("📊 Starting ETL process...")
        
        # Extract: Read CSV file
        print("  → Extracting data from CSV...")
        df = pd.read_csv(csv_path)
        print(f"  ✓ Loaded {len(df)} rows from CSV")
        
        # Transform: Clean and prepare data
        print("  → Transforming data...")
        
        # Rename columns to match database schema (remove spaces, handle special chars)
        df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_').str.replace('-', '_')
        
        # Handle date conversion
        if 'date' in df.columns:
            df['date'] = pd.to_datetime(df['date'], errors='coerce')
        
        # Clean amount column
        if 'amount' in df.columns:
            df['amount'] = pd.to_numeric(df['amount'], errors='coerce')
        
        # Clean qty column
        if 'qty' in df.columns:
            df['qty'] = pd.to_numeric(df['qty'], errors='coerce').fillna(0).astype(int)
        
        # Handle boolean columns
        if 'b2b' in df.columns:
            df['b2b'] = df['b2b'].astype(str).str.upper() == 'TRUE'
        
        # Select only columns that exist in our table
        db_columns = [
            'order_id', 'date', 'status', 'fulfilment', 'sales_channel',
            'style', 'sku', 'category', 'size', 'asin', 'courier_status',
            'qty', 'currency', 'amount', 'ship_city', 'ship_state',
            'ship_postal_code', 'ship_country', 'b2b', 'fulfilled_by'
        ]
        
        # Filter dataframe to only include columns that exist
        available_columns = [col for col in db_columns if col in df.columns]
        df_clean = df[available_columns].copy()
        
        # Remove rows with missing order_id
        df_clean = df_clean.dropna(subset=['order_id'])
        
        print(f"  ✓ Transformed {len(df_clean)} valid rows")
        
        # Load: Insert data into PostgreSQL
        print("  → Loading data into PostgreSQL...")
        
        # Check if data already exists
        with engine.connect() as conn:
            result = conn.execute(text("SELECT COUNT(*) FROM amazon_sales"))
            existing_count = result.scalar()
            
            if existing_count == 0:
                # Use to_sql for bulk insert
                df_clean.to_sql(
                    'amazon_sales',
                    engine,
                    if_exists='append',
                    index=False,
                    method='multi',
                    chunksize=1000
                )
                print(f"  ✓ Loaded {len(df_clean)} rows into database")
            else:
                print(f"  ℹ Database already contains {existing_count} rows, skipping load")
        
        print("✓ ETL process completed successfully")
        return True
        
    except Exception as e:
        print(f"✗ Error during ETL process: {e}")
        import traceback
        traceback.print_exc()
        return False


@app.route('/')
def index():
    """Main dashboard page."""
    return render_template('index.html')


@app.route('/api/stats')
def get_stats():
    """Get overall statistics."""
    try:
        with engine.connect() as conn:
            # Total orders
            total_orders = conn.execute(text("SELECT COUNT(*) FROM amazon_sales")).scalar()
            
            # Total revenue
            total_revenue = conn.execute(
                text("SELECT COALESCE(SUM(amount), 0) FROM amazon_sales WHERE amount IS NOT NULL")
            ).scalar()
            
            # Orders by status
            status_query = text("""
                SELECT status, COUNT(*) as count 
                FROM amazon_sales 
                GROUP BY status 
                ORDER BY count DESC 
                LIMIT 10
            """)
            status_data = conn.execute(status_query).fetchall()
            status_stats = [{'status': row[0], 'count': row[1]} for row in status_data]
            
            # Top categories
            category_query = text("""
                SELECT category, COUNT(*) as count, SUM(amount) as revenue
                FROM amazon_sales 
                WHERE category IS NOT NULL
                GROUP BY category 
                ORDER BY revenue DESC NULLS LAST
                LIMIT 10
            """)
            category_data = conn.execute(category_query).fetchall()
            category_stats = [
                {'category': row[0], 'count': row[1], 'revenue': float(row[2] or 0)}
                for row in category_data
            ]
            
            # Top states
            state_query = text("""
                SELECT ship_state, COUNT(*) as count, SUM(amount) as revenue
                FROM amazon_sales 
                WHERE ship_state IS NOT NULL
                GROUP BY ship_state 
                ORDER BY revenue DESC NULLS LAST
                LIMIT 10
            """)
            state_data = conn.execute(state_query).fetchall()
            state_stats = [
                {'state': row[0], 'count': row[1], 'revenue': float(row[2] or 0)}
                for row in state_data
            ]
            
            # Average order value
            avg_order_value = conn.execute(
                text("SELECT AVG(amount) FROM amazon_sales WHERE amount IS NOT NULL")
            ).scalar()
            
            return jsonify({
                'total_orders': total_orders,
                'total_revenue': float(total_revenue or 0),
                'avg_order_value': float(avg_order_value or 0),
                'status_breakdown': status_stats,
                'top_categories': category_stats,
                'top_states': state_stats
            })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/sales-by-date')
def sales_by_date():
    """Get sales aggregated by date."""
    try:
        with engine.connect() as conn:
            query = text("""
                SELECT DATE(date) as sale_date, 
                       COUNT(*) as order_count,
                       SUM(amount) as revenue
                FROM amazon_sales 
                WHERE date IS NOT NULL AND amount IS NOT NULL
                GROUP BY DATE(date)
                ORDER BY sale_date
            """)
            results = conn.execute(query).fetchall()
            
            data = [
                {
                    'date': str(row[0]),
                    'orders': row[1],
                    'revenue': float(row[2] or 0)
                }
                for row in results
            ]
            
            return jsonify(data)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/health')
def health():
    """Health check endpoint."""
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return jsonify({'status': 'healthy', 'database': 'connected'})
    except Exception as e:
        return jsonify({'status': 'unhealthy', 'error': str(e)}), 500


if __name__ == '__main__':
    print("🚀 Starting Amazon Sales Analytics ETL App...")
    
    # Initialize database connection
    if init_db():
        # Perform ETL on startup
        load_data_to_db()
        
        # Run Flask app
        app.run(host='0.0.0.0', port=5000, debug=False)
    else:
        print("✗ Failed to initialize database. Exiting...")
        exit(1)

