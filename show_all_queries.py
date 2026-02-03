import re

print("=" * 100)
print("ALL SQL QUERIES IN BACKEND/MAIN.PY")
print("=" * 100)

with open('backend/main.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

in_query = False
query_lines = []
function_name = ""
query_count = 0

for i, line in enumerate(lines):
    # Detect function definitions
    if line.strip().startswith('def '):
        function_name = line.strip()
    
    # Detect SQL queries (looking for execute statements or triple quotes with SQL)
    if 'execute(' in line or 'executemany(' in line:
        in_query = True
        query_lines = [line]
        start_line = i + 1
    elif in_query:
        query_lines.append(line)
        # Check if query ends
        if ')' in line and not line.strip().endswith(','):
            # Print the query
            query_count += 1
            print(f"\n{'='*100}")
            print(f"Query #{query_count} - Line {start_line}")
            print(f"Function: {function_name}")
            print(f"{'='*100}")
            
            # Extract and clean the SQL
            full_query = ''.join(query_lines)
            
            # Try to extract SQL from quotes
            sql_match = re.search(r'["\']+(.*?)["\']', full_query, re.DOTALL)
            if sql_match:
                sql = sql_match.group(1).strip()
                print(sql)
            else:
                print(''.join(query_lines))
            
            in_query = False
            query_lines = []

print(f"\n{'='*100}")
print(f"✅ FOUND {query_count} SQL QUERIES")
print(f"{'='*100}")
print("\n📝 To see queries in full context:")
print("   Open: backend/main.py")
print("\n🔍 Common query types:")
print("   - Customer queries: Search for 'USER'")
print("   - Room queries: Search for 'ROOM_NOS' or 'ROOM_BOOKING'")
print("   - Food queries: Search for 'FOOD_ITEMS' or 'FOOD_BOOKING'")
print("   - Admin queries: Search for 'ADMIN'")
