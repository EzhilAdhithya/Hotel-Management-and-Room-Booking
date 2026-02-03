import requests
import json
import sqlite3

# First, let's see which customers are currently registered
conn = sqlite3.connect('hotel.db')
cur = conn.cursor()

print("=" * 70)
print("CURRENT CUSTOMERS IN DATABASE")
print("=" * 70)

cur.execute("""
    SELECT CUSTOMER_ID, NAME, STATUS, ENTRY_DATE, EXIT_DATE
    FROM USER
    ORDER BY CUSTOMER_ID DESC
    LIMIT 5
""")

customers = cur.fetchall()
if customers:
    for customer in customers:
        print(f"\nCustomer ID: {customer[0]}")
        print(f"  Name: {customer[1]}")
        print(f"  Status: {customer[2]}")
        print(f"  Entry Date: {customer[3]}")
        print(f"  Exit Date: {customer[4] or 'Not checked out'}")
else:
    print("No customers found")

# Get a customer to test checkout
if customers:
    test_customer_id = customers[0][0]
    test_customer_name = customers[0][1]
    test_customer_status = customers[0][2]
    
    print("\n" + "=" * 70)
    print(f"TESTING CHECKOUT FOR: {test_customer_name} ({test_customer_id})")
    print("=" * 70)
    
    if test_customer_status == "Checked Out":
        print(f"\n⚠️  Customer {test_customer_name} is already checked out!")
        print("Cannot test checkout on this customer.")
    else:
        # Get their room bookings
        cur.execute("""
            SELECT rb.ROOM_ID, rn.TYPE, rn.STATUS
            FROM ROOM_BOOKING rb
            JOIN ROOM_NOS rn ON rb.ROOM_ID = rn.ROOM_ID
            WHERE rb.CUSTOMER_ID = ?
        """, (test_customer_id,))
        
        rooms = cur.fetchall()
        print(f"\nRooms currently booked:")
        for room in rooms:
            print(f"  Room {room[0]} ({room[1]}) - Status: {room[2]}")
        
        # Test checkout API
        print("\n" + "=" * 70)
        print("CALLING CHECKOUT API...")
        print("=" * 70)
        
        try:
            response = requests.post(
                "http://127.0.0.1:8000/customer/checkout",
                json={"customer_id": test_customer_id},
                headers={"Content-Type": "application/json"}
            )
            
            print(f"\nStatus Code: {response.status_code}")
            
            if response.status_code == 200:
                result = response.json()
                print("\n✅ CHECKOUT SUCCESSFUL!")
                print("=" * 70)
                print(f"Customer: {result.get('customer_name')}")
                print(f"Customer ID: {result.get('customer_id')}")
                print(f"Rooms Freed: {result.get('rooms_freed')}")
                print(f"Checkout Time: {result.get('checkout_time')}")
                print(f"Message: {result.get('message')}")
                print("=" * 70)
                
                # Verify changes in database
                print("\n" + "=" * 70)
                print("VERIFYING DATABASE CHANGES...")
                print("=" * 70)
                
                # Check customer status
                cur.execute("SELECT STATUS, EXIT_DATE FROM USER WHERE CUSTOMER_ID = ?", (test_customer_id,))
                customer_update = cur.fetchone()
                print(f"\n✅ Customer Status: {customer_update[0]}")
                print(f"✅ Exit Date: {customer_update[1]}")
                
                # Check room status
                cur.execute("""
                    SELECT rb.ROOM_ID, rn.STATUS, rb.EXIT_TIME
                    FROM ROOM_BOOKING rb
                    JOIN ROOM_NOS rn ON rb.ROOM_ID = rn.ROOM_ID
                    WHERE rb.CUSTOMER_ID = ?
                """, (test_customer_id,))
                
                updated_rooms = cur.fetchall()
                print(f"\n✅ Room Status Updates:")
                for room in updated_rooms:
                    print(f"  Room {room[0]}: {room[1]} (Exit Time: {room[2]})")
                
            else:
                print(f"\n❌ ERROR: {response.json()}")
                
        except requests.exceptions.ConnectionError:
            print("\n❌ ERROR: Cannot connect to backend.")
            print("Make sure the backend is running on port 8000")
        except Exception as e:
            print(f"\n❌ ERROR: {str(e)}")

conn.close()
print("\n" + "=" * 70)
print("TEST COMPLETE")
print("=" * 70)
