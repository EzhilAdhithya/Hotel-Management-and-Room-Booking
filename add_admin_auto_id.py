import sqlite3
from datetime import datetime

def generate_staff_id(first_name, job_type, date_of_joining):
    """
    Auto-generate Staff ID in format: NNN_DDMMYYJOB_XXX
    """
    conn = sqlite3.connect('hotel.db')
    cur = conn.cursor()
    
    # Get the next sequential number
    cur.execute("SELECT STAFF_ID FROM ADMIN ORDER BY STAFF_ID DESC LIMIT 1")
    last_staff = cur.fetchone()
    
    if last_staff:
        # Extract number from last staff ID (e.g., "006_..." -> 6)
        last_num = int(last_staff[0].split('_')[0])
        next_num = last_num + 1
    else:
        next_num = 1
    
    # Format: 001, 002, 003...
    num_part = str(next_num).zfill(3)
    
    # Date part: DDMMYY
    doj = datetime.strptime(date_of_joining, "%Y-%m-%d")
    date_part = doj.strftime("%d%m%y")
    
    # Job code
    job_codes = {
        "Manager": "MAN",
        "Receptionist": "REC",
        "Housekeeping": "HOU",
        "Chef": "CHE"
    }
    job_code = job_codes.get(job_type, "OTH")
    
    # First 3 letters of name (uppercase)
    name_part = first_name[:3].upper()
    
    # Combine: NNN_DDMMYYJOB_XXX
    staff_id = f"{num_part}_{date_part}{job_code}_{name_part}"
    
    conn.close()
    return staff_id


def add_admin():
    """
    Add admin with auto-generated Staff ID
    """
    print("=" * 70)
    print("ADD NEW ADMIN - AUTO STAFF ID GENERATION")
    print("=" * 70)
    
    # Get admin details from user
    first_name = input("\nFirst Name: ").strip()
    last_name = input("Last Name: ").strip()
    dob = input("Date of Birth (YYYY-MM-DD): ").strip()
    doj = input("Date of Joining (YYYY-MM-DD, press Enter for today): ").strip()
    
    if not doj:
        doj = datetime.now().strftime("%Y-%m-%d")
    
    print("\nJob Types:")
    print("1. Manager")
    print("2. Receptionist")
    print("3. Housekeeping")
    print("4. Chef")
    job_choice = input("Select Job Type (1-4): ").strip()
    
    job_types = {
        "1": "Manager",
        "2": "Receptionist",
        "3": "Housekeeping",
        "4": "Chef"
    }
    job_type = job_types.get(job_choice, "Manager")
    
    salary = float(input(f"Salary (default based on role): ") or 
                   {"Manager": 50000, "Receptionist": 35000, 
                    "Housekeeping": 28000, "Chef": 40000}[job_type])
    
    # Auto-generate username: firstname.lastname (lowercase)
    username = f"{first_name.lower()}.{last_name.lower()}"
    
    # Simple password: first name + 123
    password = f"{first_name.lower()}123"
    
    email = input(f"Email (default: {username}@hotel.com): ").strip()
    if not email:
        email = f"{username}@hotel.com"
    
    phone1 = input("Phone Number 1: ").strip()
    phone2 = input("Phone Number 2 (optional): ").strip()
    
    # Generate Staff ID
    staff_id = generate_staff_id(first_name, job_type, doj)
    
    print("\n" + "=" * 70)
    print("ADMIN DETAILS TO BE ADDED:")
    print("=" * 70)
    print(f"Staff ID:        {staff_id} (AUTO-GENERATED)")
    print(f"Name:            {first_name} {last_name}")
    print(f"Date of Birth:   {dob}")
    print(f"Date of Joining: {doj}")
    print(f"Job Type:        {job_type}")
    print(f"Salary:          Rs. {salary}")
    print(f"Username:        {username}")
    print(f"Password:        {password}")
    print(f"Email:           {email}")
    print(f"Phone 1:         {phone1}")
    print(f"Phone 2:         {phone2}")
    print("=" * 70)
    
    confirm = input("\nAdd this admin? (yes/no): ").strip().lower()
    
    if confirm != 'yes':
        print("❌ Cancelled!")
        return
    
    # Insert into database
    conn = sqlite3.connect('hotel.db')
    cur = conn.cursor()
    
    try:
        cur.execute("""
            INSERT INTO ADMIN (
                STAFF_ID, FIRST_NAME, LAST_NAME, DATE_OF_BIRTH, DATE_OF_JOINING,
                JOB_TYPE, SALARY, USERNAME, PASSWORD, EMAIL, PHONE_NO_1, PHONE_NO_2
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (staff_id, first_name, last_name, dob, doj, job_type, salary,
              username, password, email, phone1, phone2))
        
        conn.commit()
        
        print("\n" + "=" * 70)
        print("✅ ADMIN ADDED SUCCESSFULLY!")
        print("=" * 70)
        print(f"\n🔐 LOGIN CREDENTIALS:")
        print(f"   Username: {username}")
        print(f"   Password: {password}")
        print(f"\n📋 Staff ID: {staff_id}")
        print("=" * 70)
        
    except sqlite3.IntegrityError as e:
        print(f"\n❌ Error: {e}")
        print("This username or staff ID might already exist!")
    
    finally:
        conn.close()


def quick_add_admin(first_name, last_name, job_type, dob=None, phone1="0000000000"):
    """
    Quick add admin with minimal input
    """
    if not dob:
        dob = "1990-01-01"
    
    doj = datetime.now().strftime("%Y-%m-%d")
    staff_id = generate_staff_id(first_name, job_type, doj)
    
    username = f"{first_name.lower()}.{last_name.lower()}"
    password = f"{first_name.lower()}123"
    email = f"{username}@hotel.com"
    
    salaries = {
        "Manager": 50000,
        "Receptionist": 35000,
        "Housekeeping": 28000,
        "Chef": 40000
    }
    salary = salaries.get(job_type, 35000)
    
    conn = sqlite3.connect('hotel.db')
    cur = conn.cursor()
    
    try:
        cur.execute("""
            INSERT INTO ADMIN (
                STAFF_ID, FIRST_NAME, LAST_NAME, DATE_OF_BIRTH, DATE_OF_JOINING,
                JOB_TYPE, SALARY, USERNAME, PASSWORD, EMAIL, PHONE_NO_1, PHONE_NO_2
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (staff_id, first_name, last_name, dob, doj, job_type, salary,
              username, password, email, phone1, ""))
        
        conn.commit()
        
        print(f"✅ Added: {first_name} {last_name} ({job_type})")
        print(f"   Staff ID: {staff_id}")
        print(f"   Username: {username} | Password: {password}")
        
    except sqlite3.IntegrityError as e:
        print(f"❌ Error adding {first_name}: {e}")
    
    finally:
        conn.close()


if __name__ == "__main__":
    print("\n" + "=" * 70)
    print("ADMIN MANAGEMENT SYSTEM")
    print("=" * 70)
    print("\n1. Add Admin (Interactive)")
    print("2. Quick Add Admin")
    print("3. Add Multiple Admins")
    
    choice = input("\nSelect option (1-3): ").strip()
    
    if choice == "1":
        add_admin()
    
    elif choice == "2":
        print("\n=== QUICK ADD ADMIN ===")
        first_name = input("First Name: ").strip()
        last_name = input("Last Name: ").strip()
        print("\nJob Types: Manager, Receptionist, Housekeeping, Chef")
        job_type = input("Job Type: ").strip()
        quick_add_admin(first_name, last_name, job_type)
    
    elif choice == "3":
        print("\n=== ADD MULTIPLE ADMINS ===")
        print("Enter admin details (press Enter on First Name to finish)")
        
        while True:
            first_name = input("\nFirst Name (or Enter to finish): ").strip()
            if not first_name:
                break
            
            last_name = input("Last Name: ").strip()
            print("Job Types: Manager, Receptionist, Housekeeping, Chef")
            job_type = input("Job Type: ").strip()
            
            quick_add_admin(first_name, last_name, job_type)
        
        print("\n✅ All admins added!")
    
    else:
        print("Invalid choice!")
