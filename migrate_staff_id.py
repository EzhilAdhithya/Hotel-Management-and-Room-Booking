import sqlite3
import shutil
from datetime import datetime

# Backup the database first
backup_name = f"hotel_backup_staff_{datetime.now().strftime('%Y%m%d_%H%M%S')}.db"
shutil.copy2("hotel.db", backup_name)
print(f"✅ Database backed up to: {backup_name}")

# Connect to database
conn = sqlite3.connect("hotel.db")
cur = conn.cursor()

print("\n🔄 Migrating STAFF_ID from INTEGER to TEXT...")

def generate_staff_id(name: str, date_of_joining: str, job_type: str, sequence: int) -> str:
    """Generate custom staff ID: SEQ_DDMMYYJOB_XXX"""
    # Parse date (format: YYYY-MM-DD)
    if date_of_joining:
        parts = date_of_joining.split('-')
        if len(parts) == 3:
            date_str = f"{parts[2]}{parts[1]}{parts[0][2:]}"  # DDMMYY
        else:
            date_str = "010101"  # Default
    else:
        date_str = "010101"
    
    # Get first 3 letters of name (uppercase)
    name_prefix = name.strip()[:3].upper() if name else "XXX"
    
    # Get job abbreviation (first 3 letters uppercase)
    job_abbr = job_type.strip()[:3].upper() if job_type else "JOB"
    
    # Format: SEQ_DDMMYYJOB_XXX
    staff_id = f"{sequence:02d}_{date_str}{job_abbr}_{name_prefix}"
    return staff_id

# Step 1: Get existing staff data
cur.execute("SELECT STAFF_ID, NAME, DATE_OF_JOINING, JOB_TYPE FROM ADMIN ORDER BY STAFF_ID")
existing_staff = cur.fetchall()

print(f"✅ Found {len(existing_staff)} existing staff members")

# Step 2: Create new ADMIN table with TEXT STAFF_ID
cur.execute("""
CREATE TABLE IF NOT EXISTS ADMIN_NEW (
    STAFF_ID TEXT PRIMARY KEY,
    NAME TEXT,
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
print("✅ Created new ADMIN table with TEXT STAFF_ID")

# Step 3: Copy and transform existing data
for idx, staff in enumerate(existing_staff, start=1):
    old_id, name, doj, job = staff
    new_id = generate_staff_id(name, doj, job, idx)
    
    # Copy all data with new ID
    cur.execute("""
        INSERT INTO ADMIN_NEW 
        SELECT ?, NAME, DATE_OF_BIRTH, DATE_OF_JOINING, JOB_TYPE, SALARY, USERNAME, PASSWORD, EMAIL, PHONE_NO_1, PHONE_NO_2
        FROM ADMIN WHERE STAFF_ID = ?
    """, (new_id, old_id))
    
    print(f"  {old_id} → {new_id} ({name}, {job})")

print("✅ Copied and transformed staff data")

# Step 4: Drop old table and rename new one
cur.execute("DROP TABLE IF EXISTS ADMIN")
cur.execute("ALTER TABLE ADMIN_NEW RENAME TO ADMIN")
print("✅ Replaced old ADMIN table")

# Commit changes
conn.commit()
conn.close()

print("\n" + "="*60)
print("✅ STAFF_ID MIGRATION COMPLETE!")
print("="*60)
print(f"Backup saved as: {backup_name}")
print("STAFF_ID is now TEXT with format: SEQ_DDMMYYJOB_XXX")
print("\nExamples:")
print("  - Ajay (Manager, joined 01/10/20): 01_011020MAN_AJA")
print("  - Banu (Receptionist, joined 15/05/21): 02_150521REC_BAN")
print("\nRestart the backend to use the new format!")
