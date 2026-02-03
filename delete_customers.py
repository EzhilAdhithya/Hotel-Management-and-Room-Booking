import sqlite3

# Connect to database
conn = sqlite3.connect('hotel.db')
cur = conn.cursor()

# Customer IDs to delete (old integer format)
customer_ids_to_delete = ['101', '102', '103', '104', '105']

print("=" * 70)
print("DELETING CUSTOMER RECORDS")
print("=" * 70)

for customer_id in customer_ids_to_delete:
    print(f"\nProcessing Customer ID: {customer_id}")
    
    # Check if customer exists
    cur.execute("SELECT CUSTOMER_ID, NAME, STATUS FROM USER WHERE CUSTOMER_ID = ?", (customer_id,))
    customer = cur.fetchone()
    
    if customer:
        print(f"  Found: {customer[1]} (Status: {customer[2]})")
        
        # Delete related records first (foreign key constraints)
        
        # 1. Delete food bookings
        cur.execute("DELETE FROM FOOD_BOOKING WHERE CUSTOMER_ID = ?", (customer_id,))
        food_deleted = cur.rowcount
        print(f"  ✅ Deleted {food_deleted} food booking(s)")
        
        # 2. Delete transactions
        cur.execute("DELETE FROM TRANSACTIONS WHERE CUSTOMER_ID = ?", (customer_id,))
        trans_deleted = cur.rowcount
        print(f"  ✅ Deleted {trans_deleted} transaction(s)")
        
        # 3. Get room bookings and free up rooms
        cur.execute("SELECT ROOM_ID FROM ROOM_BOOKING WHERE CUSTOMER_ID = ?", (customer_id,))
        rooms = cur.fetchall()
        
        # Update room status to Available
        for room in rooms:
            cur.execute("UPDATE ROOM_NOS SET STATUS = 'Available' WHERE ROOM_ID = ?", (room[0],))
            print(f"  ✅ Freed Room {room[0]}")
        
        # Delete room bookings
        cur.execute("DELETE FROM ROOM_BOOKING WHERE CUSTOMER_ID = ?", (customer_id,))
        booking_deleted = cur.rowcount
        print(f"  ✅ Deleted {booking_deleted} room booking(s)")
        
        # 4. Get address ID before deleting customer
        cur.execute("SELECT ADDRESS_ID FROM USER WHERE CUSTOMER_ID = ?", (customer_id,))
        address_row = cur.fetchone()
        address_id = address_row[0] if address_row else None
        
        # 5. Delete customer
        cur.execute("DELETE FROM USER WHERE CUSTOMER_ID = ?", (customer_id,))
        print(f"  ✅ Deleted customer record")
        
        # 6. Delete address if exists
        if address_id:
            cur.execute("DELETE FROM ADDRESS_PROOF WHERE ID = ?", (address_id,))
            print(f"  ✅ Deleted address record (ID: {address_id})")
        
        print(f"  ✅ Customer {customer_id} completely removed")
    else:
        print(f"  ⚠️  Customer {customer_id} not found - skipping")

# Commit all changes
conn.commit()

print("\n" + "=" * 70)
print("DELETION COMPLETE")
print("=" * 70)

# Show remaining customers
print("\nREMAINING CUSTOMERS:")
cur.execute("SELECT CUSTOMER_ID, NAME, STATUS FROM USER ORDER BY CUSTOMER_ID")
remaining = cur.fetchall()

if remaining:
    for customer in remaining:
        print(f"  {customer[0]}: {customer[1]} ({customer[2]})")
else:
    print("  No customers in database")

print(f"\nTotal customers remaining: {len(remaining)}")

conn.close()
print("\n✅ Done!")
