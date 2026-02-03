import re

print("=" * 100)
print("SQL QUERY COUNT IN BACKEND/MAIN.PY")
print("=" * 100)

with open('backend/main.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Count execute statements
execute_count = len(re.findall(r'\.execute\(', content))
executemany_count = len(re.findall(r'\.executemany\(', content))

total_queries = execute_count + executemany_count

print(f"\n📊 TOTAL SQL QUERIES: {total_queries}")
print(f"   - execute() calls: {execute_count}")
print(f"   - executemany() calls: {executemany_count}")

# Count by operation type
select_count = len(re.findall(r'SELECT', content, re.IGNORECASE))
insert_count = len(re.findall(r'INSERT INTO', content, re.IGNORECASE))
update_count = len(re.findall(r'UPDATE\s+\w+\s+SET', content, re.IGNORECASE))
delete_count = len(re.findall(r'DELETE FROM', content, re.IGNORECASE))
pragma_count = len(re.findall(r'PRAGMA', content, re.IGNORECASE))

print(f"\n📋 BREAKDOWN BY OPERATION:")
print(f"   - SELECT queries: {select_count}")
print(f"   - INSERT queries: {insert_count}")
print(f"   - UPDATE queries: {update_count}")
print(f"   - DELETE queries: {delete_count}")
print(f"   - PRAGMA queries: {pragma_count}")

# Count by table
tables = {
    'USER': len(re.findall(r'FROM USER|INTO USER|UPDATE USER', content, re.IGNORECASE)),
    'ADMIN': len(re.findall(r'FROM ADMIN|INTO ADMIN|UPDATE ADMIN', content, re.IGNORECASE)),
    'ROOM_NOS': len(re.findall(r'FROM ROOM_NOS|INTO ROOM_NOS|UPDATE ROOM_NOS', content, re.IGNORECASE)),
    'ROOM_BOOKING': len(re.findall(r'FROM ROOM_BOOKING|INTO ROOM_BOOKING|UPDATE ROOM_BOOKING', content, re.IGNORECASE)),
    'FOOD_ITEMS': len(re.findall(r'FROM FOOD_ITEMS|INTO FOOD_ITEMS|UPDATE FOOD_ITEMS|DELETE FROM FOOD_ITEMS', content, re.IGNORECASE)),
    'FOOD_BOOKING': len(re.findall(r'FROM FOOD_BOOKING|INTO FOOD_BOOKING|UPDATE FOOD_BOOKING', content, re.IGNORECASE)),
    'TRANSACTIONS': len(re.findall(r'FROM TRANSACTIONS|INTO TRANSACTIONS|UPDATE TRANSACTIONS', content, re.IGNORECASE)),
    'ADDRESS_PROOF': len(re.findall(r'FROM ADDRESS_PROOF|INTO ADDRESS_PROOF|UPDATE ADDRESS_PROOF', content, re.IGNORECASE)),
}

print(f"\n📊 QUERIES BY TABLE:")
for table, count in sorted(tables.items(), key=lambda x: x[1], reverse=True):
    if count > 0:
        print(f"   - {table}: {count} queries")

# Count by endpoint/function
functions = re.findall(r'@app\.(get|post|put|delete)\("([^"]+)"\)\s*\ndef\s+(\w+)', content)

print(f"\n🔗 API ENDPOINTS WITH QUERIES: {len(functions)}")
print("\nEndpoints:")
for method, path, func_name in functions:
    print(f"   {method.upper():6} {path:30} -> {func_name}()")

print("\n" + "=" * 100)
print(f"✅ TOTAL: {total_queries} SQL EXECUTE STATEMENTS")
print("=" * 100)
