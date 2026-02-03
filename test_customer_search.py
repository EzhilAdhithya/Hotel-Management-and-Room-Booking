import requests
import sqlite3

# Get a customer ID from database
conn = sqlite3.connect('hotel.db')
cur = conn.cursor()

print("=" * 70)
print("TESTING CUSTOMER SEARCH WITH CUSTOM ID")
print("=" * 70)

# Get latest customer
cur.execute("SELECT CUSTOMER_ID, FIRST_NAME, LAST_NAME FROM USER ORDER BY CUSTOMER_ID DESC LIMIT 1")
customer = cur.fetchone()

if customer:
    test_customer_id = customer[0]
    print(f"\nTest Customer ID: {test_customer_id}")
    print(f"Name: {customer[1]} {customer[2]}")
    
    # Test API endpoint
    print("\n" + "=" * 70)
    print("CALLING API: GET /customers/{customer_id}")
    print("=" * 70)
    
    try:
        response = requests.get(f"http://127.0.0.1:8000/customers/{test_customer_id}")
        
        print(f"\nStatus Code: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print("\n✅ SUCCESS! Customer Found")
            print("=" * 70)
            print(f"Customer ID: {result.get('customer_id')}")
            print(f"First Name: {result.get('first_name')}")
            print(f"Last Name: {result.get('last_name')}")
            print(f"Email: {result.get('email_id') or 'N/A'}")
            print(f"Phone: {result.get('phone_no_1') or 'N/A'}")
            print(f"Status: {result.get('status')}")
            print(f"Members: {result.get('no_of_members')}")
            print("=" * 70)
        else:
            print(f"\n❌ ERROR: {response.json()}")
            
    except requests.exceptions.ConnectionError:
        print("\n❌ ERROR: Cannot connect to backend.")
        print("Make sure the backend is running on port 8000")
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
else:
    print("\n⚠️  No customers found in database")

conn.close()

print("\n" + "=" * 70)
print("TEST COMPLETE")
print("=" * 70)
print("\n📝 Now you can test in the frontend:")
print(f"   1. Go to Admin Dashboard → Customer Profile")
print(f"   2. Enter Customer ID: {test_customer_id if customer else 'N/A'}")
print(f"   3. Click Search")
print(f"   4. Customer details should appear!")
