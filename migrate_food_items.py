import sqlite3
import shutil
from datetime import datetime

# Backup the database first
backup_name = f"hotel_backup_food_{datetime.now().strftime('%Y%m%d_%H%M%S')}.db"
shutil.copy2("hotel.db", backup_name)
print(f"✅ Database backed up to: {backup_name}")

# Connect to database
conn = sqlite3.connect("hotel.db")
cur = conn.cursor()

print("\n🔄 Migrating FOOD_ITEMS table...")
print("Removing AVAILABILITY column, adding BREAKFAST, LUNCH, DINNER columns")

# Get existing food items
cur.execute("SELECT FOOD_ID, ITEMS, PRICE, AVAILABILITY, STATUS FROM FOOD_ITEMS")
existing_items = cur.fetchall()

print(f"\n✅ Found {len(existing_items)} existing food items")

# Create new FOOD_ITEMS table with separate meal columns
cur.execute("""
CREATE TABLE IF NOT EXISTS FOOD_ITEMS_NEW (
    FOOD_ID INTEGER PRIMARY KEY,
    ITEMS TEXT,
    PRICE REAL,
    BREAKFAST TEXT,
    LUNCH TEXT,
    DINNER TEXT,
    STATUS TEXT
);
""")

print("✅ Created new FOOD_ITEMS table structure")

# Migrate data - parse AVAILABILITY and set meal columns
for item in existing_items:
    food_id, items, price, availability, status = item
    
    # Determine which meals based on old AVAILABILITY field
    breakfast = "No"
    lunch = "No"
    dinner = "No"
    
    if availability:
        availability_lower = availability.lower()
        if "breakfast" in availability_lower:
            breakfast = "Yes"
        if "lunch" in availability_lower:
            lunch = "Yes"
        if "dinner" in availability_lower:
            dinner = "Yes"
    
    # Insert into new table
    cur.execute("""
        INSERT INTO FOOD_ITEMS_NEW (FOOD_ID, ITEMS, PRICE, BREAKFAST, LUNCH, DINNER, STATUS)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (food_id, items, price, breakfast, lunch, dinner, status))
    
    meals = []
    if breakfast == "Yes":
        meals.append("Breakfast")
    if lunch == "Yes":
        meals.append("Lunch")
    if dinner == "Yes":
        meals.append("Dinner")
    
    print(f"  {items}: {', '.join(meals) if meals else 'None'} (Status: {status})")

# Drop old table and rename new one
cur.execute("DROP TABLE FOOD_ITEMS")
cur.execute("ALTER TABLE FOOD_ITEMS_NEW RENAME TO FOOD_ITEMS")

print("\n✅ Replaced old FOOD_ITEMS table")

# Commit changes
conn.commit()

# Show final structure
print("\n" + "="*70)
print("UPDATED FOOD ITEMS:")
print("="*70)

cur.execute("SELECT FOOD_ID, ITEMS, PRICE, BREAKFAST, LUNCH, DINNER, STATUS FROM FOOD_ITEMS ORDER BY FOOD_ID")
for row in cur.fetchall():
    print(f"\nID: {row[0]} - {row[1]} (₹{row[2]})")
    print(f"  Breakfast: {row[3]}")
    print(f"  Lunch: {row[4]}")
    print(f"  Dinner: {row[5]}")
    print(f"  Status: {row[6]}")

conn.close()

print("\n" + "="*70)
print("✅ MIGRATION COMPLETE!")
print("="*70)
print(f"Backup saved as: {backup_name}")
print("\nNew structure:")
print("  - BREAKFAST column (Yes/No)")
print("  - LUNCH column (Yes/No)")
print("  - DINNER column (Yes/No)")
print("  - STATUS column (Yes/No - overall availability)")
print("\nRestart the backend to use the new schema!")
