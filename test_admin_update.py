import requests
import json

# Test admin profile update
test_data = {
    "staff_id": "01_100120MAN_ADM",  # Admin Ajay's staff ID
    "email": "ajay.admin@stayeasy.com",
    "phone_no_1": "9876543210",
    "phone_no_2": "9123456789"
}

print("Testing /admin/update-profile endpoint...")
print("=" * 60)
print(f"Staff ID: {test_data['staff_id']}")
print(f"New Email: {test_data['email']}")
print(f"New Phone 1: {test_data['phone_no_1']}")
print(f"New Phone 2: {test_data['phone_no_2']}")
print("=" * 60)

try:
    response = requests.post(
        "http://127.0.0.1:8000/admin/update-profile",
        json=test_data,
        headers={"Content-Type": "application/json"}
    )
    
    print(f"\nStatus Code: {response.status_code}")
    
    if response.status_code == 200:
        result = response.json()
        print("\n✅ SUCCESS! Profile Updated")
        print("=" * 60)
        print(f"Staff ID: {result.get('staff_id')}")
        print(f"Name: {result.get('name')}")
        print(f"Email: {result.get('email')}")
        print(f"Phone 1: {result.get('phone_no_1')}")
        print(f"Phone 2: {result.get('phone_no_2')}")
        print(f"Job: {result.get('job_type')}")
        print(f"Salary: ₹{result.get('salary'):,.2f}" if result.get('salary') else "N/A")
        print("=" * 60)
        print("\n✅ Database has been updated!")
        print("Run 'python verify_staff.py' to verify the changes.")
    else:
        print(f"\n❌ ERROR: {response.json()}")
        
except requests.exceptions.ConnectionError:
    print("\n❌ ERROR: Cannot connect to backend.")
    print("Make sure the backend is running on port 8000:")
    print("  python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload")
except Exception as e:
    print(f"\n❌ ERROR: {str(e)}")
