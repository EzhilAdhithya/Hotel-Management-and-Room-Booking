import requests
import json

# Test customer with rooms
customer_id = "CS_111025_SAN_1"

print("=" * 70)
print("TESTING CUSTOMER DETAILS WITH ROOM INFORMATION")
print("=" * 70)

try:
    response = requests.get(f"http://127.0.0.1:8000/customers/{customer_id}")
    
    print(f"\nStatus Code: {response.status_code}")
    
    if response.status_code == 200:
        customer = response.json()
        print("\n✅ SUCCESS! Customer Found")
        print("=" * 70)
        print(f"Customer ID: {customer.get('customer_id')}")
        print(f"Name: {customer.get('first_name')} {customer.get('last_name')}")
        print(f"Email: {customer.get('email_id') or 'N/A'}")
        print(f"Phone: {customer.get('phone_no_1') or 'N/A'}")
        print(f"Status: {customer.get('status')}")
        print(f"Members: {customer.get('no_of_members')}")
        
        # Display booked rooms
        rooms = customer.get('rooms', [])
        if rooms:
            print("\n🛏️  BOOKED ROOMS:")
            print("=" * 70)
            for idx, room in enumerate(rooms, 1):
                print(f"\n  Room {idx}:")
                print(f"    Room ID: {room.get('room_id')}")
                print(f"    Type: {room.get('type')}")
                print(f"    Price: ₹{room.get('price')}/night")
                print(f"    Check-in: {room.get('entry_date')}")
                print(f"    Check-out: {room.get('exit_date')}")
            print(f"\n  Total: {len(rooms)} room(s) booked")
        else:
            print("\n  No rooms currently booked")
        
        print("=" * 70)
    else:
        print(f"\n❌ ERROR: {response.json()}")
        
except requests.exceptions.ConnectionError:
    print("\n❌ ERROR: Cannot connect to backend.")
    print("Make sure the backend is running on port 8000")
except Exception as e:
    print(f"\n❌ ERROR: {str(e)}")

print("\n" + "=" * 70)
print("TEST COMPLETE")
print("=" * 70)
