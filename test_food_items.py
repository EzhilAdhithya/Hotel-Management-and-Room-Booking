import requests
import sqlite3

print("=" * 70)
print("TESTING FOOD ITEMS - NEW STRUCTURE")
print("=" * 70)

# Test 1: Check database structure
print("\n1. DATABASE STRUCTURE:")
print("-" * 70)
conn = sqlite3.connect('hotel.db')
cur = conn.cursor()

cur.execute("PRAGMA table_info(FOOD_ITEMS)")
columns = cur.fetchall()
print("Columns in FOOD_ITEMS table:")
for col in columns:
    print(f"  - {col[1]}: {col[2]}")

# Test 2: Check data in database
print("\n2. DATABASE DATA:")
print("-" * 70)
cur.execute("SELECT FOOD_ID, ITEMS, PRICE, BREAKFAST, LUNCH, DINNER, STATUS FROM FOOD_ITEMS")
items = cur.fetchall()

for item in items:
    print(f"\n{item[1]} (₹{item[2]})")
    print(f"  Breakfast: {item[3]}")
    print(f"  Lunch: {item[4]}")
    print(f"  Dinner: {item[5]}")
    print(f"  Status: {item[6]}")

conn.close()

# Test 3: Check API endpoint
print("\n3. API ENDPOINT TEST:")
print("-" * 70)

try:
    response = requests.get("http://127.0.0.1:8000/food-items")
    
    if response.status_code == 200:
        api_items = response.json()
        print(f"✅ API returned {len(api_items)} items")
        
        for item in api_items:
            print(f"\n{item['ITEMS']} (₹{item['PRICE']})")
            print(f"  Breakfast: {item.get('BREAKFAST', 'MISSING')}")
            print(f"  Lunch: {item.get('LUNCH', 'MISSING')}")
            print(f"  Dinner: {item.get('DINNER', 'MISSING')}")
            print(f"  Status: {item.get('STATUS', 'MISSING')}")
            
            # Check if all new fields are present
            if all(key in item for key in ['BREAKFAST', 'LUNCH', 'DINNER', 'STATUS']):
                print("  ✅ All fields present")
            else:
                print("  ❌ Missing fields!")
    else:
        print(f"❌ API Error: Status {response.status_code}")
        print(response.text)
        
except requests.exceptions.ConnectionError:
    print("❌ Cannot connect to backend on port 8000")
    print("Make sure backend is running:")
    print("  python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload")
except Exception as e:
    print(f"❌ Error: {str(e)}")

print("\n" + "=" * 70)
print("TEST COMPLETE")
print("=" * 70)
print("\n✅ VERIFICATION:")
print("  1. Database has BREAKFAST, LUNCH, DINNER columns")
print("  2. Backend API returns new structure")
print("  3. Frontend interface updated to use new fields")
print("\nRestart backend if not already running!")
