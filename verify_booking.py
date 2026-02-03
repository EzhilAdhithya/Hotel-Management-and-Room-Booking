import sqlite3

# Connect to database
conn = sqlite3.connect('hotel.db')
cur = conn.cursor()

print("=" * 60)
print("RECENT BOOKINGS VERIFICATION")
print("Custom Customer ID Format: CS_DDMMYY_XXX_N")
print("=" * 60)

# Get latest customer
print("\n📋 LATEST CUSTOMER:")
cur.execute("""
    SELECT CUSTOMER_ID, NAME, EMAIL_ID, PHONE_NO_1, STATUS, NO_OF_MEMBERS, DATE_OF_BOOKING
    FROM USER
    ORDER BY CUSTOMER_ID DESC
    LIMIT 1
""")
customer = cur.fetchone()
if customer:
    print(f"  Customer ID: {customer[0]}")
    print(f"  Name: {customer[1]}")
    print(f"  Email: {customer[2]}")
    print(f"  Phone: {customer[3]}")
    print(f"  Status: {customer[4]}")
    print(f"  Members: {customer[5]}")
    print(f"  Booking Date: {customer[6]}")
    customer_id = customer[0]
else:
    print("  No customers found")
    conn.close()
    exit()

# Get address for this customer
print("\n🏠 CUSTOMER ADDRESS:")
cur.execute("""
    SELECT ap.LINE_1, ap.LINE_2, ap.NATIONALITY, ap.AADHAR, ap.PASSPORT
    FROM ADDRESS_PROOF ap
    JOIN USER u ON u.ADDRESS_ID = ap.ID
    WHERE u.CUSTOMER_ID = ?
""", (customer_id,))
address = cur.fetchone()
if address:
    print(f"  Address: {address[0]}, {address[1]}")
    print(f"  Nationality: {address[2]}")
    print(f"  Aadhar: {address[3] or 'N/A'}")
    print(f"  Passport: {address[4] or 'N/A'}")

# Get room bookings for this customer
print("\n🛏️  ROOM BOOKINGS:")
cur.execute("""
    SELECT rb.BOOKING_ID, rb.ROOM_ID, rn.TYPE, rn.PRICE, rb.ENTRY_DATE, rb.EXIT_DATE
    FROM ROOM_BOOKING rb
    JOIN ROOM_NOS rn ON rb.ROOM_ID = rn.ROOM_ID
    WHERE rb.CUSTOMER_ID = ?
""", (customer_id,))
bookings = cur.fetchall()
if bookings:
    for booking in bookings:
        print(f"  Booking ID: {booking[0]}")
        print(f"    Room: {booking[1]} ({booking[2]}) - ₹{booking[3]}/night")
        print(f"    Check-in: {booking[4]} | Check-out: {booking[5]}")
        print()
else:
    print("  No bookings found")

# Get transaction for this customer
print("💳 PAYMENT TRANSACTION:")
cur.execute("""
    SELECT TRANSACTION_ID, CREDIT, DEBIT, UPI, CASH
    FROM TRANSACTIONS
    WHERE CUSTOMER_ID = ?
""", (customer_id,))
transaction = cur.fetchone()
if transaction:
    print(f"  Transaction ID: {transaction[0]}")
    print(f"  Credit: ₹{transaction[1]}")
    print(f"  Debit: ₹{transaction[2]}")
    print(f"  UPI: {transaction[3] or 'N/A'}")
    print(f"  Cash: ₹{transaction[4]}")
else:
    print("  No transaction found")

# Get room status
print("\n🚪 ROOM STATUS:")
cur.execute("""
    SELECT ROOM_ID, TYPE, STATUS
    FROM ROOM_NOS
    ORDER BY ROOM_ID
""")
rooms = cur.fetchall()
occupied = [r for r in rooms if r[2] == 'Occupied']
available = [r for r in rooms if r[2] == 'Available']
print(f"  Occupied: {len(occupied)} rooms")
print(f"  Available: {len(available)} rooms")

print("\n" + "=" * 60)
print("✅ VERIFICATION COMPLETE")
print("=" * 60)

conn.close()
