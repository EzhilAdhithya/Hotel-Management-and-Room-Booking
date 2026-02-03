import sqlite3

conn = sqlite3.connect('hotel.db')
cur = conn.cursor()

# Add more available rooms
rooms_to_add = [
    (204, 'Single', 2000, 'Available'),
    (205, 'Single', 2000, 'Available'),
    (206, 'Double', 4000, 'Available'),
    (207, 'Double', 4000, 'Available'),
    (303, 'Suite', 6000, 'Available'),
]

print("Adding available rooms...")
for room in rooms_to_add:
    try:
        cur.execute(
            "INSERT INTO ROOM_NOS (ROOM_ID, TYPE, PRICE, STATUS) VALUES (?, ?, ?, ?)",
            room
        )
        print(f"✅ Added Room {room[0]}: {room[1]} - {room[3]}")
    except sqlite3.IntegrityError:
        print(f"⚠️  Room {room[0]} already exists")

conn.commit()

# Show all rooms
print("\n" + "="*60)
print("ALL ROOMS IN DATABASE:")
print("="*60)
cur.execute("SELECT ROOM_ID, TYPE, PRICE, STATUS FROM ROOM_NOS ORDER BY ROOM_ID")
for row in cur.fetchall():
    print(f"Room {row[0]}: {row[1]} (₹{row[2]}/night) - {row[3]}")

conn.close()
print("\n✅ Done!")
