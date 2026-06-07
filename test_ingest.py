import requests
import json

# Fetching just 1 launch so we don't flood the terminal screen
API_URL = "https://lldev.thespacedevs.com/2.3.0/launches/?limit=1"

print("📡 Fetching a sample aerospace object for structural inspection...")
response = requests.get(API_URL)

if response.status_code == 200:
    data = response.json()
    launch_list = data.get("results", [])
    
    if launch_list:
        single_launch = launch_list[0]
        
        print("✅ Sample Flight Payload Extracted!\n")
        print(f"🚀 Mission Name: {single_launch.get('name')}")
        print(f"📅 Net Launch Date: {single_launch.get('net')}")
        
        # Let's inspect the keys of the nested 'rocket' component
        rocket_data = single_launch.get("rocket", {})
        print(f"📦 Nested 'rocket' object structure: {list(rocket_data.keys())}")
        
        # Let's see the deeper configuration dictionary inside the rocket
        config_data = rocket_data.get("configuration", {})
        print(f"🛠️  Deeper Rocket Configuration: Model: {config_data.get('name')} | Type: {config_data.get('type')}")
        
else:
    print(f"❌ Connection failed. Status code: {response.status_code}")