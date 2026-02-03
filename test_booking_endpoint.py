import requests
import json

# Test data
test_booking = {
    "customer": {
        "name": "SANJAY KUMAR",
        "dob": "1990-05-15",
        "email": "sanjay@test.com",
        "phone1": "9876543210",
        "phone2": "9876543211",
        "noOfMembers": "2",
        "addressLine1": "123 Main Street",
        "addressLine2": "Mumbai, Maharashtra 400001",
        "nationality": "Indian",
        "idProofType": "aadhar",
        "idProofNumber": "123456789012"
    },
    "booking": {
        "checkIn": "2025-10-15",
        "checkOut": "2025-10-17",
        "guests": "2",
        "rooms": {
            "Single": 1,
            "Double": 0,
            "Suite": 0
        },
        "totalPrice": 2000
    },
    "payment": {
        "method": "credit",
        "amount": 4000,
        "cardNumber": "1234",
        "gpayId": None
    }
}

print("Testing /customer-booking endpoint...")
print("=" * 60)

try:
    response = requests.post(
        "http://127.0.0.1:8000/customer-booking",
        json=test_booking,
        headers={"Content-Type": "application/json"}
    )
    
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    if response.status_code == 200:
        print("\n✅ SUCCESS! Booking created.")
        print(f"Customer ID: {response.json().get('customer_id')}")
        print(f"Booking ID: {response.json().get('booking_id')}")
    else:
        print(f"\n❌ ERROR: {response.json()}")
        
except requests.exceptions.ConnectionError:
    print("❌ ERROR: Cannot connect to backend. Is it running on port 8000?")
except Exception as e:
    print(f"❌ ERROR: {str(e)}")
