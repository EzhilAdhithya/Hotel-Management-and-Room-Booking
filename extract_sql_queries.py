import re

print("=" * 100)
print("SQL QUERIES USED IN BACKEND")
print("=" * 100)

# Read the backend file
with open('backend/main.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Find all SQL queries (looking for execute statements)
# Pattern to match SQL queries in execute() calls
pattern = r'(?:execute|executemany)\s*\(\s*["\']+(.*?)["\']+'

# Find all matches
matches = re.findall(pattern, content, re.DOTALL)

# Also find triple-quoted SQL
triple_quote_pattern = r'"""\s*(SELECT|INSERT|UPDATE|DELETE|CREATE|ALTER|DROP)(.*?)"""'
triple_matches = re.findall(triple_quote_pattern, content, re.DOTALL | re.IGNORECASE)

print(f"\n📊 Found {len(matches) + len(triple_matches)} SQL queries\n")

query_num = 1

# Process regular queries
for match in matches:
    # Clean up the query
    query = match.strip()
    if len(query) > 10:  # Filter out very short matches
        print(f"\n{'='*100}")
        print(f"Query #{query_num}")
        print(f"{'='*100}")
        print(query)
        query_num += 1

# Process triple-quoted queries
for match in triple_matches:
    query = (match[0] + match[1]).strip()
    print(f"\n{'='*100}")
    print(f"Query #{query_num}")
    print(f"{'='*100}")
    print(query)
    query_num += 1

print("\n" + "=" * 100)
print("✅ EXTRACTION COMPLETE")
print("=" * 100)
print("\nTo see queries in context, open: backend/main.py")
print("To search for specific operations:")
print("  - SELECT queries: Search for 'SELECT'")
print("  - INSERT queries: Search for 'INSERT'")
print("  - UPDATE queries: Search for 'UPDATE'")
print("  - DELETE queries: Search for 'DELETE'")
