# 📋 SQL Queries Location Guide

## 🎯 Main Location: `backend/main.py`

All SQL queries are in the **`backend/main.py`** file.

---

## 🔍 How to Find Queries

### Method 1: Open the File
```
File: d:\5th sem\SQL_PROJECT\backend\main.py
```

**Search for:**
- `execute(` - Find all SQL queries
- `SELECT` - Find all SELECT queries
- `INSERT` - Find all INSERT queries
- `UPDATE` - Find all UPDATE queries
- `DELETE` - Find all DELETE queries

---

### Method 2: Run Extraction Script
```powershell
python show_all_queries.py
```
This will list all SQL queries with line numbers.

---

## 📊 Common Queries by Feature

### 1️⃣ Customer Queries

**Get Customer by ID:**
```python
# Line ~140 in backend/main.py
cur.execute(
    "SELECT CUSTOMER_ID, FIRST_NAME, LAST_NAME, DATE_OF_BIRTH, EMAIL_ID, PHONE_NO_1, PHONE_NO_2, STATUS, NO_OF_MEMBERS FROM USER WHERE CUSTOMER_ID = ?",
    (customer_id,)
)
```

**Check-in Customer:**
```python
# Line ~240 in backend/main.py
conn.execute(
    "UPDATE USER SET STATUS = ? WHERE CUSTOMER_ID = ?",
    ("Checked-In", customer_id)
)
```

**Checkout Customer:**
```python
# Line ~270 in backend/main.py
conn.execute(
    "UPDATE USER SET STATUS = ? WHERE CUSTOMER_ID = ?",
    ("Checked Out", customer_id)
)
```

---

### 2️⃣ Room Queries

**Get Available Rooms:**
```python
# Line ~445 in backend/main.py
cur.execute(
    """
    SELECT ROOM_ID, PRICE, TYPE, STATUS
    FROM ROOM_NOS
    WHERE STATUS = 'Available'
    ORDER BY ROOM_ID
    """
)
```

**Book Room:**
```python
# Line ~480 in backend/main.py
conn.execute(
    """
    INSERT INTO ROOM_BOOKING (CUSTOMER_ID, ROOM_ID, ENTRY_DATE, EXIT_DATE, ENTRY_TIME, EXIT_TIME)
    VALUES (?, ?, ?, ?, ?, ?)
    """,
    (customer_id, room_id, entry_date, exit_date, entry_time, exit_time)
)
```

**Update Room Status:**
```python
# Line ~500 in backend/main.py
conn.execute(
    "UPDATE ROOM_NOS SET STATUS = ? WHERE ROOM_ID = ?",
    ("Occupied", room_id)
)
```

**Free Room (Checkout):**
```python
# Line ~290 in backend/main.py
conn.execute(
    "UPDATE ROOM_NOS SET STATUS = ? WHERE ROOM_ID = ?",
    ("Available", room_id)
)
```

---

### 3️⃣ Food Queries

**Get All Food Items:**
```python
# Line ~370 in backend/main.py
cur.execute(
    "SELECT FOOD_ID, ITEMS, PRICE, BREAKFAST, LUNCH, DINNER, STATUS FROM FOOD_ITEMS ORDER BY ITEMS"
)
```

**Add Food Item:**
```python
# Line ~405 in backend/main.py
cur.execute(
    """
    INSERT INTO FOOD_ITEMS (ITEMS, PRICE, BREAKFAST, LUNCH, DINNER, STATUS)
    VALUES (?, ?, ?, ?, ?, ?)
    """,
    (items, price, breakfast, lunch, dinner, status)
)
```

**Update Food Item:**
```python
# Line ~445 in backend/main.py
conn.execute(
    """
    UPDATE FOOD_ITEMS 
    SET ITEMS = ?, PRICE = ?, BREAKFAST = ?, LUNCH = ?, DINNER = ?, STATUS = ?
    WHERE FOOD_ID = ?
    """,
    (items, price, breakfast, lunch, dinner, status, food_id)
)
```

**Delete Food Item:**
```python
# Line ~475 in backend/main.py
conn.execute("DELETE FROM FOOD_ITEMS WHERE FOOD_ID = ?", (food_id,))
```

**Create Food Booking:**
```python
# Line ~520 in backend/main.py
conn.execute(
    """
    INSERT INTO FOOD_BOOKING (CUSTOMER_ID, FOOD_ID, NO_OF_DAYS, FOOD_PAYMENT)
    VALUES (?, ?, ?, ?)
    """,
    (customer_id, food_id, no_of_days, food_payment)
)
```

---

### 4️⃣ Admin Queries

**Admin Login:**
```python
# Line ~110 in backend/main.py
cur.execute(
    "SELECT STAFF_ID, FIRST_NAME, LAST_NAME, JOB_TYPE, USERNAME FROM ADMIN WHERE USERNAME = ? AND PASSWORD = ?",
    (username, password)
)
```

**Get Admin Details:**
```python
# Line ~180 in backend/main.py
cur.execute(
    "SELECT STAFF_ID, FIRST_NAME, LAST_NAME, DATE_OF_BIRTH, DATE_OF_JOINING, JOB_TYPE, SALARY, EMAIL, PHONE_NO_1, PHONE_NO_2 FROM ADMIN WHERE STAFF_ID = ?",
    (staff_id,)
)
```

**Update Admin Profile:**
```python
# Line ~330 in backend/main.py
conn.execute(
    "UPDATE ADMIN SET EMAIL = ?, PHONE_NO_1 = ?, PHONE_NO_2 = ? WHERE STAFF_ID = ?",
    (email, phone_no_1, phone_no_2, staff_id)
)
```

---

## 🗂️ Query Categories

| Category | Tables Used | Location in Code |
|----------|-------------|------------------|
| **Customer Management** | USER | Lines ~140-250 |
| **Room Management** | ROOM_NOS, ROOM_BOOKING | Lines ~440-530 |
| **Food Management** | FOOD_ITEMS, FOOD_BOOKING | Lines ~365-540 |
| **Admin Management** | ADMIN | Lines ~110-350 |
| **Transactions** | TRANSACTIONS | Lines ~600-650 |

---

## 🔧 Quick Search Commands

**Find all SELECT queries:**
```powershell
Select-String -Path "backend/main.py" -Pattern "SELECT" -Context 2,2
```

**Find all INSERT queries:**
```powershell
Select-String -Path "backend/main.py" -Pattern "INSERT" -Context 2,2
```

**Find all UPDATE queries:**
```powershell
Select-String -Path "backend/main.py" -Pattern "UPDATE" -Context 2,2
```

**Find queries for specific table:**
```powershell
# Find USER table queries
Select-String -Path "backend/main.py" -Pattern "FROM USER|INTO USER|UPDATE USER" -Context 2,2

# Find ROOM_NOS table queries
Select-String -Path "backend/main.py" -Pattern "FROM ROOM_NOS|INTO ROOM_NOS|UPDATE ROOM_NOS" -Context 2,2

# Find FOOD_ITEMS table queries
Select-String -Path "backend/main.py" -Pattern "FROM FOOD_ITEMS|INTO FOOD_ITEMS|UPDATE FOOD_ITEMS" -Context 2,2
```

---

## 📝 View Queries in VS Code

1. Open `backend/main.py`
2. Press `Ctrl+F` to search
3. Search for:
   - `execute(` - All queries
   - `SELECT` - Read operations
   - `INSERT` - Create operations
   - `UPDATE` - Update operations
   - `DELETE` - Delete operations

---

## ✅ Summary

**All SQL queries are in ONE file:**
- **File:** `backend/main.py`
- **Location:** `d:\5th sem\SQL_PROJECT\backend\main.py`

**To extract queries:**
```powershell
python show_all_queries.py
```

**To view in editor:**
- Open `backend/main.py` in VS Code
- Search for `execute(` or specific SQL keywords

**Every API endpoint has its SQL queries right in the function!** 🎯
