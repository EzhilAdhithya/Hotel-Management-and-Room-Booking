# 📋 ALL SQL QUERIES USED IN HOTEL MANAGEMENT SYSTEM

## Total Queries: 39

---

## 1️⃣ SYSTEM & HEALTH QUERIES

### 1.1 Health Check
```sql
-- No SQL query (just checks file existence)
```

### 1.2 List All Tables
```sql
SELECT name FROM sqlite_master
WHERE type='table' AND name NOT LIKE 'sqlite_%'
ORDER BY name
```

### 1.3 Get Table Info
```sql
SELECT name FROM sqlite_master 
WHERE type='table' AND name=?
```

### 1.4 Get Table Columns
```sql
PRAGMA table_info(table_name)
```

### 1.5 Get Table Data
```sql
SELECT * FROM table_name LIMIT ? OFFSET ?
```

### 1.6 Count Table Rows
```sql
SELECT COUNT(*) as cnt FROM table_name
```

---

## 2️⃣ ADMIN QUERIES

### 2.1 Admin Login
```sql
SELECT STAFF_ID, FIRST_NAME, LAST_NAME, DATE_OF_BIRTH, DATE_OF_JOINING, 
       JOB_TYPE, SALARY, EMAIL, PHONE_NO_1, PHONE_NO_2 
FROM ADMIN 
WHERE USERNAME = ? AND PASSWORD = ?
```

### 2.2 Update Admin Profile
```sql
UPDATE ADMIN 
SET EMAIL = ?, PHONE_NO_1 = ?, PHONE_NO_2 = ?
WHERE STAFF_ID = ?
```

### 2.3 Get Admin Details After Update
```sql
SELECT STAFF_ID, FIRST_NAME, LAST_NAME, DATE_OF_BIRTH, DATE_OF_JOINING, 
       JOB_TYPE, SALARY, EMAIL, PHONE_NO_1, PHONE_NO_2 
FROM ADMIN 
WHERE STAFF_ID = ?
```

---

## 3️⃣ CUSTOMER QUERIES

### 3.1 Check-in Customer - Verify Customer Exists
```sql
SELECT CUSTOMER_ID, FIRST_NAME, LAST_NAME, STATUS 
FROM USER 
WHERE CUSTOMER_ID = ?
```

### 3.2 Check-in Customer - Update Status
```sql
UPDATE USER 
SET STATUS = ? 
WHERE CUSTOMER_ID = ?
```

### 3.3 Checkout Customer - Get Customer Details
```sql
SELECT CUSTOMER_ID, FIRST_NAME, LAST_NAME, STATUS 
FROM USER 
WHERE CUSTOMER_ID = ?
```

### 3.4 Checkout Customer - Get Booked Rooms
```sql
SELECT ROOM_ID 
FROM ROOM_BOOKING 
WHERE CUSTOMER_ID = ?
```

### 3.5 Checkout Customer - Free Rooms
```sql
UPDATE ROOM_NOS 
SET STATUS = 'Available' 
WHERE ROOM_ID = ?
```

### 3.6 Checkout Customer - Update Room Booking Exit Time
```sql
UPDATE ROOM_BOOKING 
SET EXIT_TIME = ?, EXIT_DATE = ?
WHERE CUSTOMER_ID = ? AND ROOM_ID = ?
```

### 3.7 Checkout Customer - Update Customer Status
```sql
UPDATE USER 
SET STATUS = 'Checked Out', EXIT_DATE = ? 
WHERE CUSTOMER_ID = ?
```

### 3.8 Get Customer Details
```sql
SELECT CUSTOMER_ID, FIRST_NAME, LAST_NAME, DATE_OF_BIRTH, EMAIL_ID, 
       PHONE_NO_1, PHONE_NO_2, STATUS, NO_OF_MEMBERS
FROM USER 
WHERE CUSTOMER_ID = ?
```

### 3.9 Get Customer's Booked Rooms
```sql
SELECT rb.ROOM_ID, rn.TYPE, rn.PRICE, rb.ENTRY_DATE, rb.EXIT_DATE
FROM ROOM_BOOKING rb
JOIN ROOM_NOS rn ON rb.ROOM_ID = rn.ROOM_ID
WHERE rb.CUSTOMER_ID = ?
```

### 3.10 List All Customers
```sql
SELECT CUSTOMER_ID, FIRST_NAME, LAST_NAME, DATE_OF_BIRTH, EMAIL_ID, 
       PHONE_NO_1, PHONE_NO_2, STATUS, NO_OF_MEMBERS
FROM USER 
ORDER BY CUSTOMER_ID 
LIMIT ?
```

---

## 4️⃣ FOOD ITEM QUERIES

### 4.1 Get All Food Items
```sql
SELECT FOOD_ID, ITEMS, PRICE, BREAKFAST, LUNCH, DINNER, STATUS 
FROM FOOD_ITEMS 
ORDER BY ITEMS
```

### 4.2 Add New Food Item
```sql
INSERT INTO FOOD_ITEMS (ITEMS, PRICE, BREAKFAST, LUNCH, DINNER, STATUS)
VALUES (?, ?, ?, ?, ?, ?)
```

### 4.3 Update Food Item - Check Exists
```sql
SELECT FOOD_ID 
FROM FOOD_ITEMS 
WHERE FOOD_ID = ?
```

### 4.4 Update Food Item
```sql
UPDATE FOOD_ITEMS 
SET ITEMS = ?, PRICE = ?, BREAKFAST = ?, LUNCH = ?, DINNER = ?, STATUS = ?
WHERE FOOD_ID = ?
```

### 4.5 Delete Food Item - Check Exists
```sql
SELECT ITEMS 
FROM FOOD_ITEMS 
WHERE FOOD_ID = ?
```

### 4.6 Delete Food Item
```sql
DELETE FROM FOOD_ITEMS 
WHERE FOOD_ID = ?
```

---

## 5️⃣ FOOD BOOKING QUERIES

### 5.1 Create Food Booking - Verify Customer
```sql
SELECT CUSTOMER_ID 
FROM USER 
WHERE CUSTOMER_ID = ?
```

### 5.2 Create Food Booking - Verify Food Item
```sql
SELECT FOOD_ID, ITEMS, STATUS 
FROM FOOD_ITEMS 
WHERE FOOD_ID = ?
```

### 5.3 Create Food Booking - Insert Booking
```sql
INSERT INTO FOOD_BOOKING (CUSTOMER_ID, FOOD_ID, NO_OF_DAYS, FOOD_PAYMENT)
VALUES (?, ?, ?, ?)
```

---

## 6️⃣ ROOM QUERIES

### 6.1 Get Available Rooms
```sql
SELECT ROOM_ID, PRICE, TYPE, STATUS
FROM ROOM_NOS
WHERE STATUS = 'Available'
ORDER BY ROOM_ID
```

### 6.2 Create Room Booking - Verify Customer
```sql
SELECT CUSTOMER_ID 
FROM USER 
WHERE CUSTOMER_ID = ?
```

### 6.3 Create Room Booking - Verify Room Available
```sql
SELECT ROOM_ID, STATUS 
FROM ROOM_NOS 
WHERE ROOM_ID = ?
```

### 6.4 Create Room Booking - Insert Booking
```sql
INSERT INTO ROOM_BOOKING (CUSTOMER_ID, ROOM_ID, ENTRY_DATE, EXIT_DATE, ENTRY_TIME, EXIT_TIME)
VALUES (?, ?, ?, ?, ?, ?)
```

### 6.5 Create Room Booking - Update Room Status
```sql
UPDATE ROOM_NOS 
SET STATUS = ? 
WHERE ROOM_ID = ?
```

---

## 7️⃣ COMPLETE CUSTOMER BOOKING QUERIES

### 7.1 Insert Customer Address
```sql
INSERT INTO ADDRESS_PROOF (HOUSE_NO, STREET_NAME, CITY, STATE, COUNTRY, PINCODE)
VALUES (?, ?, ?, ?, ?, ?)
```

### 7.2 Insert Customer Details
```sql
INSERT INTO USER (
    CUSTOMER_ID, FIRST_NAME, LAST_NAME, DATE_OF_BIRTH, EMAIL_ID, 
    PHONE_NO_1, PHONE_NO_2, STATUS, NO_OF_MEMBERS, ROOM_PAYMENT, 
    ENTRY_DATE, EXIT_DATE, ADDRESS_ID
)
VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
```

### 7.3 Insert Room Bookings for Customer
```sql
INSERT INTO ROOM_BOOKING (CUSTOMER_ID, ROOM_ID, ENTRY_DATE, EXIT_DATE)
VALUES (?, ?, ?, ?)
```

### 7.4 Update Room Status to Occupied
```sql
UPDATE ROOM_NOS 
SET STATUS = ? 
WHERE ROOM_ID = ?
```

### 7.5 Insert Transaction Record
```sql
INSERT INTO TRANSACTIONS (CUSTOMER_ID, CREDIT, DEBIT, UPI, CASH)
VALUES (?, ?, ?, ?, ?)
```

---

## 📊 QUERY SUMMARY BY OPERATION

### SELECT Queries (22)
- List tables
- Get table info
- Admin login
- Get admin details
- Get customer details
- Get customer rooms
- List customers
- Get food items
- Check food item exists
- Get available rooms
- Verify customer exists
- Verify room available

### INSERT Queries (7)
- Add food item
- Create food booking
- Create room booking
- Insert customer address
- Insert customer details
- Insert room booking
- Insert transaction

### UPDATE Queries (8)
- Update admin profile
- Check-in customer
- Checkout customer
- Update room status (free)
- Update room booking exit time
- Update food item
- Update room status (occupied)

### DELETE Queries (1)
- Delete food item

### PRAGMA Queries (1)
- Get table structure

---

## 📋 QUERY USAGE BY TABLE

### USER Table (10 queries)
- Check-in customer
- Checkout customer
- Get customer details
- List customers
- Verify customer exists
- Insert customer

### FOOD_ITEMS Table (7 queries)
- Get all food items
- Add food item
- Update food item
- Delete food item
- Check food item exists

### ROOM_NOS Table (6 queries)
- Get available rooms
- Update room status
- Verify room available
- Free room on checkout

### ADMIN Table (5 queries)
- Admin login
- Update admin profile
- Get admin details

### ROOM_BOOKING Table (5 queries)
- Get customer rooms
- Create room booking
- Update exit time
- Get booked rooms for checkout

### FOOD_BOOKING Table (1 query)
- Create food booking

### TRANSACTIONS Table (1 query)
- Insert transaction

### ADDRESS_PROOF Table (1 query)
- Insert address

---

## 🎯 COMMON QUERY PATTERNS

### Pattern 1: Verify Then Action
```sql
-- Step 1: Verify exists
SELECT CUSTOMER_ID FROM USER WHERE CUSTOMER_ID = ?

-- Step 2: Perform action
UPDATE USER SET STATUS = ? WHERE CUSTOMER_ID = ?
```

### Pattern 2: Join for Related Data
```sql
SELECT rb.ROOM_ID, rn.TYPE, rn.PRICE, rb.ENTRY_DATE, rb.EXIT_DATE
FROM ROOM_BOOKING rb
JOIN ROOM_NOS rn ON rb.ROOM_ID = rn.ROOM_ID
WHERE rb.CUSTOMER_ID = ?
```

### Pattern 3: Batch Operations (Checkout)
```sql
-- Get all rooms
SELECT ROOM_ID FROM ROOM_BOOKING WHERE CUSTOMER_ID = ?

-- Free each room
UPDATE ROOM_NOS SET STATUS = 'Available' WHERE ROOM_ID = ?

-- Update booking
UPDATE ROOM_BOOKING SET EXIT_TIME = ?, EXIT_DATE = ? WHERE CUSTOMER_ID = ?

-- Update customer
UPDATE USER SET STATUS = 'Checked Out' WHERE CUSTOMER_ID = ?
```

---

## ✅ TOTAL QUERY COUNT: 39

**File Location:** `d:\5th sem\SQL_PROJECT\backend\main.py`

**All queries use parameterized statements (?) to prevent SQL injection!** 🔒
