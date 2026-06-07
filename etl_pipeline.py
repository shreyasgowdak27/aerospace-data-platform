import requests
import psycopg2

# 1. Configuration Constants
API_URL = "https://lldev.thespacedevs.com/2.3.0/launches/?limit=5"
DB_SETTINGS = {
    "host": "localhost",
    "port": "5432",
    "user": "platform_engineer",
    "password": "my_secure_password_123",
    "database": "aerospace_warehouse"
}

def run_etl():
    # --- PHASE 1: EXTRACT ---
    print("📡 [1/3] Extracting raw records from external API...")
    response = requests.get(API_URL)
    
    if response.status_code != 200:
        print(f"❌ Extraction failed. Status code: {response.status_code}")
        return
        
    raw_data = response.json()
    launches = raw_data.get("results", [])
    print(f"✅ Extracted {len(launches)} items from the network stream.")

    # --- PHASE 2 & 3: TRANSFORM & LOAD ---
    print("🔌 [2/3] Connecting to local PostgreSQL warehouse...")
    connection = psycopg2.connect(**DB_SETTINGS)
    cursor = connection.cursor()
    
    # SQL query with an 'UPSERT' clause to prevent duplicate primary keys
    insert_query = """
    INSERT INTO processed_launches (id, name, launch_date, rocket_name)
    VALUES (%s, %s, %s, %s)
    ON CONFLICT (id) DO NOTHING;
    """
    
    print("🚀 [3/3] Transforming shapes and loading records into table...")
    loaded_count = 0
    
    for item in launches:
        # Transformation: Extracting and flattening nested elements safely
        launch_id = item.get("id")
        launch_name = item.get("name")
        launch_date = item.get("net")  # Kept as ISO string, Postgres timestamps auto-parse this safely!
        
        # Digging down into the nested dictionary layer we mapped earlier
        rocket_obj = item.get("rocket", {})
        config_obj = rocket_obj.get("configuration", {})
        rocket_name = config_obj.get("name", "Unknown Rocket")
        
        # Load: Execute the insert statement
        cursor.execute(insert_query, (launch_id, launch_name, launch_date, rocket_name))
        loaded_count += 1

    # Save changes permanently and close channels
    connection.commit()
    cursor.close()
    connection.close()
    
    print(f"\n🎉 ETL Pipeline execution complete! Processed and loaded {loaded_count} records safely.")

if __name__ == "__main__":
    run_etl()