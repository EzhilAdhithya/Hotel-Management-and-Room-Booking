# 📊 Database Commands Guide

## 🔍 View Database Schema & Data

### Option 1: View All Tables Schema
```powershell
python view_database_schema.py
```
Shows complete database structure with:
- All tables
- Column names and types
- Sample data from each table
- Record counts

---

### Option 2: View Specific Table
```powershell
python view_table.py TABLE_NAME
```

**Examples:**
```powershell
# View customers
python view_table.py USER

# View admin staff
python view_table.py ADMIN

# View rooms
python view_table.py ROOM_NOS

# View room bookings
python view_table.py ROOM_BOOKING

# View food items
python view_table.py FOOD_ITEMS

# View food bookings
python view_table.py FOOD_BOOKING
```

---

### Option 3: Quick Python Commands

**List all tables:**
```powershell
python -c "import sqlite3; conn = sqlite3.connect('hotel.db'); cur = conn.cursor(); cur.execute('SELECT name FROM sqlite_master WHERE type=\"table\"'); [print(t[0]) for t in cur.fetchall()]"
```

**Count customers:**
```powershell
python -c "import sqlite3; conn = sqlite3.connect('hotel.db'); cur = conn.cursor(); cur.execute('SELECT COUNT(*) FROM USER'); print(f'Total Customers: {cur.fetchone()[0]}')"
```

**Count admins:**
```powershell
python -c "import sqlite3; conn = sqlite3.connect('hotel.db'); cur = conn.cursor(); cur.execute('SELECT COUNT(*) FROM ADMIN'); print(f'Total Admin Staff: {cur.fetchone()[0]}')"
```

**Count available rooms:**
```powershell
python -c "import sqlite3; conn = sqlite3.connect('hotel.db'); cur = conn.cursor(); cur.execute('SELECT COUNT(*) FROM ROOM_NOS WHERE STATUS=\"Available\"'); print(f'Available Rooms: {cur.fetchone()[0]}')"
```

**View all customers:**
```powershell
python -c "import sqlite3; conn = sqlite3.connect('hotel.db'); cur = conn.cursor(); cur.execute('SELECT CUSTOMER_ID, FIRST_NAME, LAST_NAME, STATUS FROM USER'); [print(f'{r[0]} - {r[1]} {r[2]} ({r[3]})') for r in cur.fetchall()]"
```

**View all food items:**
```powershell
python -c "import sqlite3; conn = sqlite3.connect('hotel.db'); cur = conn.cursor(); cur.execute('SELECT ITEMS, PRICE, BREAKFAST, LUNCH, DINNER, STATUS FROM FOOD_ITEMS'); [print(f'{r[0]} - Rs.{r[1]} (B:{r[2]}, L:{r[3]}, D:{r[4]}) - {r[5]}') for r in cur.fetchall()]"
```

---

## 📋 Available Tables

1. **USER** - Customer information
2. **ADMIN** - Admin staff details
3. **ROOM_NOS** - Room inventory
4. **ROOM_BOOKING** - Room reservations
5. **FOOD_ITEMS** - Food menu
6. **FOOD_BOOKING** - Food orders
7. **TRANSACTIONS** - Payment records
8. **ADDRESS_PROOF** - Customer addresses

---

## 🛠️ Common Tasks

### View Customer Details
```powershell
python view_table.py USER
```

### View Admin Staff
```powershell
python view_table.py ADMIN
```

### View Room Status
```powershell
python view_table.py ROOM_NOS
```

### View Food Menu
```powershell
python view_table.py FOOD_ITEMS
```

### View All Bookings
```powershell
python view_table.py ROOM_BOOKING
```

---

## 💡 Tips

**To see just table names:**
```powershell
python view_table.py
```

**To see complete database:**
```powershell
python view_database_schema.py
```

**To run custom SQL:**
```powershell
python -c "import sqlite3; conn = sqlite3.connect('hotel.db'); cur = conn.cursor(); cur.execute('YOUR SQL HERE'); print(cur.fetchall())"
```

---

## 🔧 Install SQLite Browser (Optional)

If you want a GUI tool:

1. Download from: https://sqlitebrowser.org/
2. Install DB Browser for SQLite
3. Open `hotel.db` file
4. Browse tables visually

---

## ✅ Quick Reference

| Command | Purpose |
|---------|---------|
| `python view_database_schema.py` | View all tables |
| `python view_table.py USER` | View customers |
| `python view_table.py ADMIN` | View staff |
| `python view_table.py ROOM_NOS` | View rooms |
| `python view_table.py FOOD_ITEMS` | View food menu |

**All scripts are ready to use!** 🎉
