import psycopg2

# Defining the login credentials to our local Docker warehouse
DB_SETTINGS = {
    "host": "localhost",
    "port": "5432",
    "user": "platform_engineer",
    "password": "my_secure_password_123",
    "database": "aerospace_warehouse"
}

print("🔌 Attempting to connect to the local PostgreSQL vault...")

try:
    # Open a communication channel to the database
    connection = psycopg2.connect(**DB_SETTINGS)
    
    # Create a cursor object (this allows us to execute SQL commands)
    cursor = connection.cursor()
    
    # Run a simple built-in Postgres test query to ask for its version
    cursor.execute("SELECT version();")
    db_version = cursor.fetchone()
    
    print("✅ Connection Successful!")
    print(f"🖥️  Database Engine Details: {db_version[0]}\n")
    
    # Clean up and close the connections safely
    cursor.close()
    connection.close()
    print("🔒 Connection closed safely.")

except Exception as error:
    print(f"❌ Connection failed! Error details:\n{error}")