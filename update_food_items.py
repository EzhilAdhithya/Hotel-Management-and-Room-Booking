import sqlite3

conn = sqlite3.connect('hotel.db')
cur = conn.cursor()

print("=" * 70)
print("UPDATING FOOD ITEMS - AVAILABILITY & STATUS")
print("=" * 70)

# Update existing food items with proper AVAILABILITY (meal time) and STATUS (yes/no)
updates = [
    # (FOOD_ID, AVAILABILITY (meal time), STATUS (yes/no))
    (501, 'Breakfast', 'Yes'),  # Idly
    (502, 'Breakfast', 'Yes'),  # Dosa
    (503, 'Lunch,Dinner', 'Yes'),  # Biryani
    (504, 'Lunch,Dinner', 'No'),   # Pizza - not available
    (505, 'Breakfast,Lunch,Dinner', 'Yes'),  # Coffee - all times
]

for food_id, availability, status in updates:
    cur.execute(
        "UPDATE FOOD_ITEMS SET AVAILABILITY = ?, STATUS = ? WHERE FOOD_ID = ?",
        (availability, status, food_id)
    )
    cur.execute("SELECT ITEMS FROM FOOD_ITEMS WHERE FOOD_ID = ?", (food_id,))
    item_name = cur.fetchone()[0]
    print(f"✅ {item_name}: {availability} - {status}")

conn.commit()

# Show updated food items
print("\n" + "=" * 70)
print("UPDATED FOOD ITEMS:")
print("=" * 70)

cur.execute("SELECT FOOD_ID, ITEMS, PRICE, AVAILABILITY, STATUS FROM FOOD_ITEMS ORDER BY FOOD_ID")
for row in cur.fetchall():
    print(f"\nID: {row[0]}")
    print(f"  Item: {row[1]}")
    print(f"  Price: ₹{row[2]}")
    print(f"  Meal Time: {row[3]}")
    print(f"  Available: {row[4]}")

conn.close()

print("\n" + "=" * 70)
print("✅ FOOD ITEMS UPDATED!")
print("=" * 70)
print("\nLegend:")
print("  AVAILABILITY = Meal time (Breakfast/Lunch/Dinner)")
print("  STATUS = Available or not (Yes/No)")
