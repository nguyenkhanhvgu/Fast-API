import psycopg2

try:
    # Test PostgreSQL connection
    conn = psycopg2.connect(
        host="localhost",
        database="postgres",
        user="postgres",
        password="vinamilk1",
        port="5432"
    )
    print("✅ PostgreSQL connection successful!")
    
    # Check if fastapi_tutorial database exists
    cur = conn.cursor()
    cur.execute("SELECT datname FROM pg_database WHERE datname = 'fastapi_tutorial';")
    result = cur.fetchone()
    
    if result:
        print("✅ Database 'fastapi_tutorial' exists!")
    else:
        print("Creating database 'fastapi_tutorial'...")
        conn.autocommit = True
        cur.execute("CREATE DATABASE fastapi_tutorial;")
        print("✅ Database 'fastapi_tutorial' created!")
    
    cur.close()
    conn.close()

except psycopg2.Error as e:
    print(f"❌ PostgreSQL connection failed: {e}")

print("Test completed!")
