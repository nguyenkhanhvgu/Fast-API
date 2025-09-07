"""
Test PostgreSQL connection
"""
import os
from dotenv import load_dotenv
import psycopg2
from sqlalchemy import create_engine, text

# Load environment variables
load_dotenv()

def test_psycopg2_connection():
    """Test direct psycopg2 connection"""
    try:
        conn = psycopg2.connect(
            host="localhost",
            database="fastapi_tutorial",
            user="postgres", 
            password="vinamilk1",
            port="5432"
        )
        print("✅ Direct psycopg2 connection successful!")
        
        # Test query
        cur = conn.cursor()
        cur.execute("SELECT version();")
        version = cur.fetchone()
        print(f"PostgreSQL version: {version[0]}")
        
        cur.close()
        conn.close()
        return True
        
    except psycopg2.Error as e:
        print(f"❌ psycopg2 connection failed: {e}")
        return False

def test_sqlalchemy_connection():
    """Test SQLAlchemy connection"""
    try:
        database_url = os.getenv("DATABASE_URL", "postgresql://postgres:vinamilk1@localhost:5432/fastapi_tutorial")
        engine = create_engine(database_url)
        
        # Test connection
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            print("✅ SQLAlchemy connection successful!")
            print(f"Test query result: {result.fetchone()}")
        
        return True
        
    except Exception as e:
        print(f"❌ SQLAlchemy connection failed: {e}")
        return False

def test_database_exists():
    """Test if the database exists"""
    try:
        conn = psycopg2.connect(
            host="localhost",
            database="postgres",  # Connect to default postgres database
            user="postgres",
            password="vinamilk1",
            port="5432"
        )
        
        cur = conn.cursor()
        cur.execute("SELECT datname FROM pg_database WHERE datname = 'fastapi_tutorial';")
        result = cur.fetchone()
        
        if result:
            print("✅ Database 'fastapi_tutorial' exists!")
        else:
            print("❌ Database 'fastapi_tutorial' does not exist!")
            print("Creating database...")
            
            # Create database
            conn.autocommit = True
            cur.execute("CREATE DATABASE fastapi_tutorial;")
            print("✅ Database 'fastapi_tutorial' created successfully!")
            
        cur.close()
        conn.close()
        return True
        
    except psycopg2.Error as e:
        print(f"❌ Database check failed: {e}")
        return False

if __name__ == "__main__":
    print("Testing PostgreSQL connection...")
    print("=" * 50)
    
    # Test if database exists (and create if not)
    test_database_exists()
    print()
    
    # Test direct connection
    test_psycopg2_connection()
    print()
    
    # Test SQLAlchemy connection
    test_sqlalchemy_connection()
