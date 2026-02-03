import sqlite3

# Connect to database
conn = sqlite3.connect('hotel.db')
cur = conn.cursor()

print("=" * 70)
print("STAFF MEMBERS WITH CUSTOM IDs")
print("Format: SEQ_DDMMYYJOB_XXX")
print("=" * 70)

# Get all staff
cur.execute("""
    SELECT STAFF_ID, NAME, DATE_OF_BIRTH, DATE_OF_JOINING, JOB_TYPE, SALARY, USERNAME, EMAIL, PHONE_NO_1
    FROM ADMIN
    ORDER BY STAFF_ID
""")

staff_members = cur.fetchall()

if staff_members:
    for staff in staff_members:
        print(f"\n📋 STAFF ID: {staff[0]}")
        print(f"   Name: {staff[1]}")
        print(f"   Job: {staff[4]}")
        print(f"   Date of Joining: {staff[3]}")
        print(f"   Date of Birth: {staff[2]}")
        print(f"   Salary: ₹{staff[5]:,.2f}" if staff[5] else "   Salary: N/A")
        print(f"   Username: {staff[6]}")
        print(f"   Email: {staff[7]}")
        print(f"   Phone: {staff[8]}")
else:
    print("  No staff members found")

print("\n" + "=" * 70)
print(f"✅ Total Staff: {len(staff_members)}")
print("=" * 70)

# Show ID format breakdown for first staff
if staff_members:
    first_id = staff_members[0][0]
    print(f"\n📝 ID Format Example: {first_id}")
    parts = first_id.split('_')
    if len(parts) == 3:
        print(f"   Sequence: {parts[0]}")
        print(f"   Date+Job: {parts[1][:6]} (DDMMYY) + {parts[1][6:]} (Job)")
        print(f"   Name: {parts[2]} (First 3 letters)")

conn.close()
