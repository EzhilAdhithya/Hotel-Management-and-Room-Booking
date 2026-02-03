import sqlite3
import sys

def view_table(table_name):
    conn = sqlite3.connect('hotel.db')
    cur = conn.cursor()
    
    print("=" * 100)
    print(f"TABLE: {table_name}")
    print("=" * 100)
    
    # Get table structure
    cur.execute(f"PRAGMA table_info({table_name})")
    columns = cur.fetchall()
    
    print(f"\n{'#':<5} {'Column Name':<25} {'Type':<15} {'Not Null':<10} {'Primary Key':<15}")
    print("-" * 100)
    
    for col in columns:
        print(f"{col[0]:<5} {col[1]:<25} {col[2]:<15} {'YES' if col[3] else 'NO':<10} {'YES' if col[5] else 'NO':<15}")
    
    # Get row count
    cur.execute(f"SELECT COUNT(*) FROM {table_name}")
    count = cur.fetchone()[0]
    
    print(f"\n📊 Total Records: {count}")
    
    # Show all data
    if count > 0:
        cur.execute(f"SELECT * FROM {table_name}")
        rows = cur.fetchall()
        
        print(f"\n📝 All Data:")
        print("=" * 100)
        
        # Get column names
        col_names = [description[0] for description in cur.description]
        
        for idx, row in enumerate(rows, 1):
            print(f"\nRecord #{idx}:")
            print("-" * 100)
            for i, value in enumerate(row):
                print(f"  {col_names[i]:<25}: {value}")
    
    conn.close()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python view_table.py TABLE_NAME")
        print("\nAvailable tables:")
        conn = sqlite3.connect('hotel.db')
        cur = conn.cursor()
        cur.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
        for table in cur.fetchall():
            if table[0] != 'sqlite_sequence':
                print(f"  - {table[0]}")
        conn.close()
    else:
        view_table(sys.argv[1])
