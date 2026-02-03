import sqlite3

conn = sqlite3.connect('hotel.db')
cur = conn.cursor()

tables = cur.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
print('Tables:', [t[0] for t in tables])

for table in tables:
    table_name = table[0]
    print(f'\n{table_name}:')
    columns = cur.execute(f'PRAGMA table_info({table_name})').fetchall()
    for col in columns:
        print(f'  {col[1]} ({col[2]})')

conn.close()
