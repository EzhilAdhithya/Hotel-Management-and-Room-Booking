import sqlite3
from datetime import datetime

conn = sqlite3.connect('hotel.db')
cur = conn.cursor()

print("=" * 70)
print("ADDING NEW ADMIN: RAM CHARAN")
print("=" * 70)

# Details
first_name = "Ram"
last_name = "Charan"
date_of_birth = "1987-06-12"
date_of_joining = "2020-05-23"
job_type = "Chef"
salary = 40000

# Generate custom Staff ID
# Format: SEQ_DDMMYYJOB_XXX
# Get sequence number (count of existing staff + 1)
cur.execute("SELECT COUNT(*) FROM ADMIN")
seq_num = cur.fetchone()[0] + 1

# Get date components from date_of_joining
doj = datetime.strptime(date_of_joining, "%Y-%m-%d")
dd = doj.strftime("%d")
mm = doj.strftime("%m")
yy = doj.strftime("%y")

# Get first 3 letters of job type
job_code = job_type[:3].upper()

# Generate staff ID: SEQ_DDMMYYJOB_XXX
staff_id = f"{seq_num:03d}_{dd}{mm}{yy}{job_code}_{first_name[:3].upper()}"

print(f"\nGenerated Staff ID: {staff_id}")
print(f"Name: {first_name} {last_name}")
print(f"Date of Birth: {date_of_birth}")
print(f"Date of Joining: {date_of_joining}")
print(f"Job Type: {job_type}")
print(f"Salary: ₹{salary}")

# Generate username and password
username = f"{first_name.lower()}.{last_name.lower()}"
password = f"{first_name.lower()}123"  # Simple password

print(f"\nLogin Credentials:")
print(f"Username: {username}")
print(f"Password: {password}")

# Insert into ADMIN table
try:
    cur.execute("""
        INSERT INTO ADMIN (
            STAFF_ID, FIRST_NAME, LAST_NAME, DATE_OF_BIRTH, DATE_OF_JOINING, 
            JOB_TYPE, SALARY, USERNAME, PASSWORD
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        staff_id, first_name, last_name, date_of_birth, date_of_joining,
        job_type, salary, username, password
    ))
    
    conn.commit()
    print("\n" + "=" * 70)
    print("✅ ADMIN ADDED SUCCESSFULLY!")
    print("=" * 70)
    
    # Verify insertion
    cur.execute("""
        SELECT STAFF_ID, FIRST_NAME, LAST_NAME, DATE_OF_BIRTH, DATE_OF_JOINING, 
               JOB_TYPE, SALARY, USERNAME
        FROM ADMIN 
        WHERE STAFF_ID = ?
    """, (staff_id,))
    
    result = cur.fetchone()
    if result:
        print("\nVerified Admin Details:")
        print(f"  Staff ID: {result[0]}")
        print(f"  Name: {result[1]} {result[2]}")
        print(f"  DOB: {result[3]}")
        print(f"  Joined: {result[4]}")
        print(f"  Job: {result[5]}")
        print(f"  Salary: ₹{result[6]}")
        print(f"  Username: {result[7]}")
    
    # Show all admins
    print("\n" + "=" * 70)
    print("ALL ADMIN STAFF:")
    print("=" * 70)
    cur.execute("""
        SELECT STAFF_ID, FIRST_NAME, LAST_NAME, JOB_TYPE, SALARY 
        FROM ADMIN 
        ORDER BY STAFF_ID
    """)
    
    for row in cur.fetchall():
        print(f"{row[0]} - {row[1]} {row[2]} ({row[3]}) - ₹{row[4]}")
    
except sqlite3.IntegrityError as e:
    print(f"\n❌ ERROR: {e}")
    print("This admin might already exist!")
except Exception as e:
    print(f"\n❌ ERROR: {e}")

conn.close()

print("\n" + "=" * 70)
print("You can now login with:")
print(f"  Username: {username}")
print(f"  Password: {password}")
print("=" * 70)
