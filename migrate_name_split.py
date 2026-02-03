import sqlite3
import shutil
from datetime import datetime

# Backup the database first
backup_name = f"hotel_backup_name_{datetime.now().strftime('%Y%m%d_%H%M%S')}.db"
shutil.copy2("hotel.db", backup_name)
print(f"✅ Database backed up to: {backup_name}")

# Connect to database
conn = sqlite3.connect("hotel.db")
cur = conn.cursor()

print("\n🔄 Migrating NAME to FIRST_NAME and LAST_NAME...")

# ============================================
# MIGRATE USER TABLE
# ============================================
print("\n1. Migrating USER table...")

# Create new USER table with split names
cur.execute("""
CREATE TABLE IF NOT EXISTS USER_NEW (
    CUSTOMER_ID TEXT PRIMARY KEY,
    FIRST_NAME TEXT,
    LAST_NAME TEXT,
    DATE_OF_BIRTH DATE,
    EMAIL_ID TEXT,
    PHONE_NO_1 TEXT,
    PHONE_NO_2 TEXT,
    STATUS TEXT,
    NO_OF_MEMBERS INTEGER,
    DATE_OF_BOOKING DATE,
    ROOM_PAYMENT REAL,
    ENTRY_DATE DATE,
    EXIT_DATE DATE,
    ADDRESS_ID INTEGER,
    FOREIGN KEY (ADDRESS_ID) REFERENCES ADDRESS_PROOF(ID)
);
""")

# Copy and split existing names
cur.execute("SELECT * FROM USER")
users = cur.fetchall()

for user in users:
    customer_id = user[0]
    full_name = user[1] if user[1] else ""
    
    # Split name into first and last
    name_parts = full_name.strip().split(maxsplit=1)
    first_name = name_parts[0] if len(name_parts) > 0 else ""
    last_name = name_parts[1] if len(name_parts) > 1 else ""
    
    # Insert into new table
    cur.execute("""
        INSERT INTO USER_NEW 
        (CUSTOMER_ID, FIRST_NAME, LAST_NAME, DATE_OF_BIRTH, EMAIL_ID, PHONE_NO_1, PHONE_NO_2,
         STATUS, NO_OF_MEMBERS, DATE_OF_BOOKING, ROOM_PAYMENT, ENTRY_DATE, EXIT_DATE, ADDRESS_ID)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (customer_id, first_name, last_name, user[2], user[3], user[4], user[5], 
          user[6], user[7], user[8], user[9], user[10], user[11], user[12]))
    
    print(f"  {customer_id}: '{full_name}' → First: '{first_name}', Last: '{last_name}'")

# Drop old table and rename
cur.execute("DROP TABLE USER")
cur.execute("ALTER TABLE USER_NEW RENAME TO USER")
print("✅ USER table migrated")

# ============================================
# MIGRATE ADMIN TABLE
# ============================================
print("\n2. Migrating ADMIN table...")

# Create new ADMIN table with split names
cur.execute("""
CREATE TABLE IF NOT EXISTS ADMIN_NEW (
    STAFF_ID TEXT PRIMARY KEY,
    FIRST_NAME TEXT,
    LAST_NAME TEXT,
    DATE_OF_BIRTH DATE,
    DATE_OF_JOINING DATE,
    JOB_TYPE TEXT,
    SALARY REAL,
    USERNAME TEXT,
    PASSWORD TEXT,
    EMAIL TEXT,
    PHONE_NO_1 TEXT,
    PHONE_NO_2 TEXT
);
""")

# Copy and split existing names
cur.execute("SELECT * FROM ADMIN")
admins = cur.fetchall()

for admin in admins:
    staff_id = admin[0]
    full_name = admin[1] if admin[1] else ""
    
    # Split name into first and last
    name_parts = full_name.strip().split(maxsplit=1)
    first_name = name_parts[0] if len(name_parts) > 0 else ""
    last_name = name_parts[1] if len(name_parts) > 1 else ""
    
    # Insert into new table
    cur.execute("""
        INSERT INTO ADMIN_NEW 
        (STAFF_ID, FIRST_NAME, LAST_NAME, DATE_OF_BIRTH, DATE_OF_JOINING, JOB_TYPE, SALARY,
         USERNAME, PASSWORD, EMAIL, PHONE_NO_1, PHONE_NO_2)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (staff_id, first_name, last_name, admin[2], admin[3], admin[4], admin[5],
          admin[6], admin[7], admin[8], admin[9], admin[10]))
    
    print(f"  {staff_id}: '{full_name}' → First: '{first_name}', Last: '{last_name}'")

# Drop old table and rename
cur.execute("DROP TABLE ADMIN")
cur.execute("ALTER TABLE ADMIN_NEW RENAME TO ADMIN")
print("✅ ADMIN table migrated")

# Commit changes
conn.commit()
conn.close()

print("\n" + "="*70)
print("✅ MIGRATION COMPLETE!")
print("="*70)
print(f"Backup saved as: {backup_name}")
print("\nChanges:")
print("  - USER.NAME → USER.FIRST_NAME + USER.LAST_NAME")
print("  - ADMIN.NAME → ADMIN.FIRST_NAME + ADMIN.LAST_NAME")
print("\nRestart the backend and frontend to use the new schema!")
