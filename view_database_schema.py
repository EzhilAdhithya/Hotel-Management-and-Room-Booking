import sqlite3

print("=" * 80)
print("HOTEL DATABASE SCHEMA")
print("=" * 80)

conn = sqlite3.connect('hotel.db')
cur = conn.cursor()

# Get all tables
cur.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
tables = cur.fetchall()

print(f"\n📊 Total Tables: {len(tables)}\n")

for table in tables:
    table_name = table[0]
    
    print("=" * 80)
    print(f"📋 TABLE: {table_name}")
    print("=" * 80)
    
    # Get table structure
    cur.execute(f"PRAGMA table_info({table_name})")
    columns = cur.fetchall()
    
    print(f"\n{'Column Name':<25} {'Type':<15} {'Nullable':<10} {'Key':<15}")
    print("-" * 80)
    
    for col in columns:
        col_id = col[0]
        col_name = col[1]
        col_type = col[2]
        not_null = "NOT NULL" if col[3] else "NULL"
        is_pk = "PRIMARY KEY" if col[5] else ""
        
        print(f"{col_name:<25} {col_type:<15} {not_null:<10} {is_pk:<15}")
    
    # Get row count
    cur.execute(f"SELECT COUNT(*) FROM {table_name}")
    count = cur.fetchone()[0]
    print(f"\n📊 Total Records: {count}")
    
    # Show sample data (first 3 rows)
    if count > 0:
        cur.execute(f"SELECT * FROM {table_name} LIMIT 3")
        rows = cur.fetchall()
        
        print(f"\n📝 Sample Data (first {min(3, count)} rows):")
        print("-" * 80)
        
        # Get column names
        col_names = [description[0] for description in cur.description]
        
        for row in rows:
            print()
            for i, value in enumerate(row):
                print(f"  {col_names[i]}: {value}")
    
    print("\n")

conn.close()

print("=" * 80)
print("✅ SCHEMA DISPLAY COMPLETE")
print("=" * 80)
print("\nTo view specific table:")
print("  python view_table.py TABLE_NAME")
print("\nAvailable tables:")
for table in tables:
    print(f"  - {table[0]}")
