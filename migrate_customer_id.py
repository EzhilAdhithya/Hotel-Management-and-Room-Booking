import sqlite3
import shutil
from datetime import datetime

# Backup the database first
backup_name = f"hotel_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.db"
shutil.copy2("hotel.db", backup_name)
print(f"✅ Database backed up to: {backup_name}")

# Connect to database
conn = sqlite3.connect("hotel.db")
cur = conn.cursor()

print("\n🔄 Migrating CUSTOMER_ID from INTEGER to TEXT...")

# Step 1: Create new USER table with TEXT CUSTOMER_ID
cur.execute("""
CREATE TABLE IF NOT EXISTS USER_NEW (
    CUSTOMER_ID TEXT PRIMARY KEY,
    NAME TEXT,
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
print("✅ Created new USER table with TEXT CUSTOMER_ID")

# Step 2: Copy existing data (convert INTEGER IDs to TEXT)
cur.execute("""
INSERT INTO USER_NEW 
SELECT CAST(CUSTOMER_ID AS TEXT), NAME, DATE_OF_BIRTH, EMAIL_ID, PHONE_NO_1, PHONE_NO_2,
       STATUS, NO_OF_MEMBERS, DATE_OF_BOOKING, ROOM_PAYMENT, ENTRY_DATE, EXIT_DATE, ADDRESS_ID
FROM USER
""")
print("✅ Copied existing customer data")

# Step 3: Create new ROOM_BOOKING table with TEXT CUSTOMER_ID
cur.execute("""
CREATE TABLE IF NOT EXISTS ROOM_BOOKING_NEW (
    BOOKING_ID INTEGER PRIMARY KEY AUTOINCREMENT,
    CUSTOMER_ID TEXT,
    ROOM_ID INTEGER,
    ENTRY_DATE DATE,
    EXIT_DATE DATE,
    ENTRY_TIME TIME,
    EXIT_TIME TIME,
    FOREIGN KEY (CUSTOMER_ID) REFERENCES USER_NEW(CUSTOMER_ID),
    FOREIGN KEY (ROOM_ID) REFERENCES ROOM_NOS(ROOM_ID)
);
""")
print("✅ Created new ROOM_BOOKING table")

# Step 4: Copy existing bookings
cur.execute("""
INSERT INTO ROOM_BOOKING_NEW 
SELECT BOOKING_ID, CAST(CUSTOMER_ID AS TEXT), ROOM_ID, ENTRY_DATE, EXIT_DATE, ENTRY_TIME, EXIT_TIME
FROM ROOM_BOOKING
""")
print("✅ Copied existing room bookings")

# Step 5: Create new FOOD_BOOKING table
cur.execute("""
CREATE TABLE IF NOT EXISTS FOOD_BOOKING_NEW (
    FOOD_BOOKING_ID INTEGER PRIMARY KEY AUTOINCREMENT,
    CUSTOMER_ID TEXT,
    FOOD_ID INTEGER,
    NO_OF_DAYS INTEGER,
    FOOD_PAYMENT REAL,
    FOREIGN KEY (CUSTOMER_ID) REFERENCES USER_NEW(CUSTOMER_ID),
    FOREIGN KEY (FOOD_ID) REFERENCES FOOD_ITEMS(FOOD_ID)
);
""")
print("✅ Created new FOOD_BOOKING table")

# Step 6: Copy existing food bookings
cur.execute("""
INSERT INTO FOOD_BOOKING_NEW 
SELECT FOOD_BOOKING_ID, CAST(CUSTOMER_ID AS TEXT), FOOD_ID, NO_OF_DAYS, FOOD_PAYMENT
FROM FOOD_BOOKING
""")
print("✅ Copied existing food bookings")

# Step 7: Create new TRANSACTIONS table
cur.execute("""
CREATE TABLE IF NOT EXISTS TRANSACTIONS_NEW (
    TRANSACTION_ID INTEGER PRIMARY KEY AUTOINCREMENT,
    CUSTOMER_ID TEXT,
    CREDIT REAL,
    DEBIT REAL,
    UPI TEXT,
    CASH REAL,
    FOREIGN KEY (CUSTOMER_ID) REFERENCES USER_NEW(CUSTOMER_ID)
);
""")
print("✅ Created new TRANSACTIONS table")

# Step 8: Copy existing transactions
cur.execute("""
INSERT INTO TRANSACTIONS_NEW 
SELECT TRANSACTION_ID, CAST(CUSTOMER_ID AS TEXT), CREDIT, DEBIT, UPI, CASH
FROM TRANSACTIONS
""")
print("✅ Copied existing transactions")

# Step 9: Drop old tables
cur.execute("DROP TABLE IF EXISTS ROOM_BOOKING")
cur.execute("DROP TABLE IF EXISTS FOOD_BOOKING")
cur.execute("DROP TABLE IF EXISTS TRANSACTIONS")
cur.execute("DROP TABLE IF EXISTS USER")
print("✅ Dropped old tables")

# Step 10: Rename new tables
cur.execute("ALTER TABLE USER_NEW RENAME TO USER")
cur.execute("ALTER TABLE ROOM_BOOKING_NEW RENAME TO ROOM_BOOKING")
cur.execute("ALTER TABLE FOOD_BOOKING_NEW RENAME TO FOOD_BOOKING")
cur.execute("ALTER TABLE TRANSACTIONS_NEW RENAME TO TRANSACTIONS")
print("✅ Renamed new tables")

# Commit changes
conn.commit()
conn.close()

print("\n" + "="*60)
print("✅ MIGRATION COMPLETE!")
print("="*60)
print(f"Backup saved as: {backup_name}")
print("CUSTOMER_ID is now TEXT and supports custom formats like: CS_101025_SAN_1")
print("\nYou can now run the application with custom customer IDs!")
