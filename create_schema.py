import psycopg2

DB_SETTINGS = {
    "host": "localhost",
    "port": "5432",
    "user": "platform_engineer",
    "password": "my_secure_password_123",
    "database": "aerospace_warehouse"
}

def init_warehouse():
    print("🛠️  Connecting to create the database schema...")
    connection = psycopg2.connect(**DB_SETTINGS)
    cursor = connection.cursor()
    
    # SQL query to build our target relational table
    create_table_query = """
    DROP TABLE IF EXISTS processed_launches;
    
    CREATE TABLE processed_launches (
        id VARCHAR(50) PRIMARY KEY,
        name VARCHAR(255) NOT NULL,
        launch_date TIMESTAMP WITH TIME ZONE,
        rocket_name VARCHAR(100)
    );
    """
    
    try:
        # Execute the SQL structure commands
        cursor.execute(create_table_query)
        
        # Save the changes permanently to the database
        connection.commit()
        print("✅ Success: 'processed_launches' table created and verified!")
        
    except Exception as e:
        print(f"❌ Failed to build schema: {e}")
        connection.rollback()
        
    finally:
        cursor.close()
        connection.close()
        print("🔒 Connection closed safely.")

if __name__ == "__main__":
    init_warehouse()