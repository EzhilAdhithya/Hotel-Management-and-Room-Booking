# 🗄️ DATABASE SCHEMA - HOTEL MANAGEMENT SYSTEM

## Database: hotel.db

---

## 📋 TABLE SCHEMAS

### 1. USER (Customers Table)

**Description:** Stores customer information and booking details

```sql
CREATE TABLE USER (
    CUSTOMER_ID     TEXT PRIMARY KEY,
    FIRST_NAME      TEXT,
    LAST_NAME       TEXT,
    DATE_OF_BIRTH   DATE,
    EMAIL_ID        TEXT,
    PHONE_NO_1      TEXT,
    PHONE_NO_2      TEXT,
    STATUS          TEXT,
    NO_OF_MEMBERS   INTEGER,
    DATE_OF_BOOKING DATE,
    ROOM_PAYMENT    REAL,
    ENTRY_DATE      DATE,
    EXIT_DATE       DATE,
    ADDRESS_ID      INTEGER
);
```

**Columns:**
| Column | Type | Description | Example |
|--------|------|-------------|---------|
| CUSTOMER_ID | TEXT | Primary Key, Format: CS_DDMMYY_XXX_N | CS_111025_SAN_1 |
| FIRST_NAME | TEXT | Customer's first name | SANJAY |
| LAST_NAME | TEXT | Customer's last name | KUMAR |
| DATE_OF_BIRTH | DATE | Birth date (YYYY-MM-DD) | 1990-05-15 |
| EMAIL_ID | TEXT | Email address | sanjay@test.com |
| PHONE_NO_1 | TEXT | Primary phone number | 9876543210 |
| PHONE_NO_2 | TEXT | Secondary phone number | 9876543211 |
| STATUS | TEXT | Booking status | Registered/Checked-In/Checked Out |
| NO_OF_MEMBERS | INTEGER | Number of people | 2 |
| DATE_OF_BOOKING | DATE | Booking date | 2025-10-10 |
| ROOM_PAYMENT | REAL | Total room payment | 4000.0 |
| ENTRY_DATE | DATE | Check-in date | 2025-10-15 |
| EXIT_DATE | DATE | Check-out date | 2025-10-17 |
| ADDRESS_ID | INTEGER | Foreign key to ADDRESS_PROOF | 6 |

**Sample Data:**
```
CUSTOMER_ID: CS_111025_SAN_1
FIRST_NAME: SANJAY
LAST_NAME: KUMAR
STATUS: Registered
NO_OF_MEMBERS: 2
```

---

### 2. ADMIN (Staff Table)

**Description:** Stores admin/staff information and credentials

```sql
CREATE TABLE ADMIN (
    STAFF_ID        TEXT PRIMARY KEY,
    FIRST_NAME      TEXT,
    LAST_NAME       TEXT,
    DATE_OF_BIRTH   DATE,
    DATE_OF_JOINING DATE,
    JOB_TYPE        TEXT,
    SALARY          REAL,
    USERNAME        TEXT UNIQUE,
    PASSWORD        TEXT,
    EMAIL           TEXT,
    PHONE_NO_1      TEXT,
    PHONE_NO_2      TEXT
);
```

**Columns:**
| Column | Type | Description | Example |
|--------|------|-------------|---------|
| STAFF_ID | TEXT | Primary Key, Format: NNN_DDMMYYJOB_XXX | 001_100120MAN_ADM |
| FIRST_NAME | TEXT | Staff first name | Admin |
| LAST_NAME | TEXT | Staff last name | Ajay |
| DATE_OF_BIRTH | DATE | Birth date | 1985-03-20 |
| DATE_OF_JOINING | DATE | Joining date | 2020-01-10 |
| JOB_TYPE | TEXT | Role/Position | Manager/Chef/Receptionist |
| SALARY | REAL | Monthly salary | 50000.0 |
| USERNAME | TEXT | Login username (unique) | admin_ajay |
| PASSWORD | TEXT | Login password | admin123 |
| EMAIL | TEXT | Email address | admin@hotel.com |
| PHONE_NO_1 | TEXT | Primary phone | 9876543210 |
| PHONE_NO_2 | TEXT | Secondary phone | 9876543211 |

**Sample Data:**
```
STAFF_ID: 001_100120MAN_ADM
FIRST_NAME: Admin
LAST_NAME: Ajay
JOB_TYPE: Manager
USERNAME: admin_ajay
```

---

### 3. ROOM_NOS (Rooms Table)

**Description:** Stores room inventory and pricing

```sql
CREATE TABLE ROOM_NOS (
    ROOM_ID INTEGER PRIMARY KEY,
    PRICE   REAL,
    TYPE    TEXT,
    STATUS  TEXT
);
```

**Columns:**
| Column | Type | Description | Example |
|--------|------|-------------|---------|
| ROOM_ID | INTEGER | Primary Key, Room number | 201 |
| PRICE | REAL | Price per night | 3000.0 |
| TYPE | TEXT | Room type | Single/Double/Suite |
| STATUS | TEXT | Availability status | Available/Occupied |

**Sample Data:**
```
ROOM_ID: 201
PRICE: 3000.0
TYPE: Single
STATUS: Available
```

---

### 4. ROOM_BOOKING (Room Reservations Table)

**Description:** Stores room booking records

```sql
CREATE TABLE ROOM_BOOKING (
    BOOKING_ID  INTEGER PRIMARY KEY AUTOINCREMENT,
    CUSTOMER_ID TEXT,
    ROOM_ID     INTEGER,
    ENTRY_DATE  DATE,
    EXIT_DATE   DATE,
    ENTRY_TIME  TIME,
    EXIT_TIME   TIME,
    FOREIGN KEY (CUSTOMER_ID) REFERENCES USER(CUSTOMER_ID),
    FOREIGN KEY (ROOM_ID) REFERENCES ROOM_NOS(ROOM_ID)
);
```

**Columns:**
| Column | Type | Description | Example |
|--------|------|-------------|---------|
| BOOKING_ID | INTEGER | Primary Key, Auto-increment | 7 |
| CUSTOMER_ID | TEXT | Foreign key to USER | CS_111025_SAN_1 |
| ROOM_ID | INTEGER | Foreign key to ROOM_NOS | 201 |
| ENTRY_DATE | DATE | Check-in date | 2025-10-15 |
| EXIT_DATE | DATE | Check-out date | 2025-10-17 |
| ENTRY_TIME | TIME | Check-in time | 14:30:00 |
| EXIT_TIME | TIME | Check-out time | 11:00:00 |

**Sample Data:**
```
BOOKING_ID: 7
CUSTOMER_ID: CS_111025_BAV_1
ROOM_ID: 204
ENTRY_DATE: 2025-10-29
EXIT_DATE: 2025-10-30
```

---

### 5. FOOD_ITEMS (Food Menu Table)

**Description:** Stores food menu items with availability

```sql
CREATE TABLE FOOD_ITEMS (
    FOOD_ID   INTEGER PRIMARY KEY AUTOINCREMENT,
    ITEMS     TEXT,
    PRICE     REAL,
    BREAKFAST TEXT,
    LUNCH     TEXT,
    DINNER    TEXT,
    STATUS    TEXT
);
```

**Columns:**
| Column | Type | Description | Example |
|--------|------|-------------|---------|
| FOOD_ID | INTEGER | Primary Key, Auto-increment | 501 |
| ITEMS | TEXT | Food item name | Biryani |
| PRICE | REAL | Price per item | 250.0 |
| BREAKFAST | TEXT | Available for breakfast | Yes/No |
| LUNCH | TEXT | Available for lunch | Yes/No |
| DINNER | TEXT | Available for dinner | Yes/No |
| STATUS | TEXT | Item availability | Yes/No |

**Sample Data:**
```
FOOD_ID: 503
ITEMS: Biryani
PRICE: 250.0
BREAKFAST: No
LUNCH: Yes
DINNER: Yes
STATUS: Yes
```

---

### 6. FOOD_BOOKING (Food Orders Table)

**Description:** Stores food booking/order records

```sql
CREATE TABLE FOOD_BOOKING (
    FOOD_BOOKING_ID INTEGER PRIMARY KEY AUTOINCREMENT,
    CUSTOMER_ID     TEXT,
    FOOD_ID         INTEGER,
    NO_OF_DAYS      INTEGER,
    FOOD_PAYMENT    REAL,
    FOREIGN KEY (CUSTOMER_ID) REFERENCES USER(CUSTOMER_ID),
    FOREIGN KEY (FOOD_ID) REFERENCES FOOD_ITEMS(FOOD_ID)
);
```

**Columns:**
| Column | Type | Description | Example |
|--------|------|-------------|---------|
| FOOD_BOOKING_ID | INTEGER | Primary Key, Auto-increment | 6 |
| CUSTOMER_ID | TEXT | Foreign key to USER | CS_111025_IND_1 |
| FOOD_ID | INTEGER | Foreign key to FOOD_ITEMS | 503 |
| NO_OF_DAYS | INTEGER | Number of days | 1 |
| FOOD_PAYMENT | REAL | Total payment | 250.0 |

**Sample Data:**
```
FOOD_BOOKING_ID: 6
CUSTOMER_ID: CS_111025_IND_1
FOOD_ID: 503
NO_OF_DAYS: 1
FOOD_PAYMENT: 250.0
```

---

### 7. TRANSACTIONS (Payment Records Table)

**Description:** Stores payment transaction records

```sql
CREATE TABLE TRANSACTIONS (
    TRANSACTION_ID INTEGER PRIMARY KEY AUTOINCREMENT,
    CUSTOMER_ID    TEXT,
    CREDIT         REAL,
    DEBIT          REAL,
    UPI            TEXT,
    CASH           REAL,
    FOREIGN KEY (CUSTOMER_ID) REFERENCES USER(CUSTOMER_ID)
);
```

**Columns:**
| Column | Type | Description | Example |
|--------|------|-------------|---------|
| TRANSACTION_ID | INTEGER | Primary Key, Auto-increment | 1006 |
| CUSTOMER_ID | TEXT | Foreign key to USER | CS_111025_SAN_1 |
| CREDIT | REAL | Credit amount | 4000.0 |
| DEBIT | REAL | Debit amount | 0.0 |
| UPI | TEXT | UPI transaction ID | NULL |
| CASH | REAL | Cash amount | 0.0 |

**Sample Data:**
```
TRANSACTION_ID: 1006
CUSTOMER_ID: CS_111025_SAN_1
CREDIT: 4000.0
DEBIT: 0.0
```

---

### 8. ADDRESS_PROOF (Customer Address Table)

**Description:** Stores customer address details

```sql
CREATE TABLE ADDRESS_PROOF (
    ADDRESS_ID  INTEGER PRIMARY KEY AUTOINCREMENT,
    HOUSE_NO    TEXT,
    STREET_NAME TEXT,
    CITY        TEXT,
    STATE       TEXT,
    COUNTRY     TEXT,
    PINCODE     TEXT
);
```

**Columns:**
| Column | Type | Description | Example |
|--------|------|-------------|---------|
| ADDRESS_ID | INTEGER | Primary Key, Auto-increment | 6 |
| HOUSE_NO | TEXT | House/Building number | 123 |
| STREET_NAME | TEXT | Street name | MG Road |
| CITY | TEXT | City name | Bangalore |
| STATE | TEXT | State name | Karnataka |
| COUNTRY | TEXT | Country name | India |
| PINCODE | TEXT | Postal code | 560001 |

---

## 🔗 RELATIONSHIPS (Foreign Keys)

### ROOM_BOOKING Table
```
CUSTOMER_ID → USER(CUSTOMER_ID)
ROOM_ID → ROOM_NOS(ROOM_ID)
```

### FOOD_BOOKING Table
```
CUSTOMER_ID → USER(CUSTOMER_ID)
FOOD_ID → FOOD_ITEMS(FOOD_ID)
```

### TRANSACTIONS Table
```
CUSTOMER_ID → USER(CUSTOMER_ID)
```

### USER Table
```
ADDRESS_ID → ADDRESS_PROOF(ADDRESS_ID)
```

---

## 📊 ENTITY RELATIONSHIP DIAGRAM (ERD)

```
┌─────────────────┐
│  ADDRESS_PROOF  │
│  - ADDRESS_ID   │◄──┐
│  - HOUSE_NO     │   │
│  - STREET_NAME  │   │
│  - CITY         │   │
│  - STATE        │   │
│  - COUNTRY      │   │
│  - PINCODE      │   │
└─────────────────┘   │
                      │
                      │ ADDRESS_ID
                      │
┌─────────────────┐   │
│      USER       │   │
│  - CUSTOMER_ID  │───┘
│  - FIRST_NAME   │◄──┐
│  - LAST_NAME    │   │
│  - EMAIL_ID     │   │
│  - PHONE_NO_1   │   │
│  - STATUS       │   │
│  - NO_OF_MEMBERS│   │
└─────────────────┘   │
        │             │
        │ CUSTOMER_ID │ CUSTOMER_ID
        │             │
        ▼             │
┌─────────────────┐   │
│  ROOM_BOOKING   │   │
│  - BOOKING_ID   │   │
│  - CUSTOMER_ID  │───┘
│  - ROOM_ID      │───┐
│  - ENTRY_DATE   │   │
│  - EXIT_DATE    │   │
└─────────────────┘   │
                      │ ROOM_ID
                      │
                      ▼
                ┌─────────────────┐
                │    ROOM_NOS     │
                │  - ROOM_ID      │
                │  - PRICE        │
                │  - TYPE         │
                │  - STATUS       │
                └─────────────────┘

┌─────────────────┐
│      USER       │
│  - CUSTOMER_ID  │───┐
└─────────────────┘   │
                      │ CUSTOMER_ID
                      │
                      ▼
                ┌─────────────────┐
                │  FOOD_BOOKING   │
                │  - BOOKING_ID   │
                │  - CUSTOMER_ID  │
                │  - FOOD_ID      │───┐
                │  - NO_OF_DAYS   │   │
                └─────────────────┘   │
                                      │ FOOD_ID
                                      │
                                      ▼
                                ┌─────────────────┐
                                │   FOOD_ITEMS    │
                                │  - FOOD_ID      │
                                │  - ITEMS        │
                                │  - PRICE        │
                                │  - BREAKFAST    │
                                │  - LUNCH        │
                                │  - DINNER       │
                                │  - STATUS       │
                                └─────────────────┘

┌─────────────────┐
│      USER       │
│  - CUSTOMER_ID  │───┐
└─────────────────┘   │
                      │ CUSTOMER_ID
                      │
                      ▼
                ┌─────────────────┐
                │  TRANSACTIONS   │
                │  - TRANS_ID     │
                │  - CUSTOMER_ID  │
                │  - CREDIT       │
                │  - DEBIT        │
                │  - UPI          │
                │  - CASH         │
                └─────────────────┘

┌─────────────────┐
│      ADMIN      │
│  - STAFF_ID     │
│  - FIRST_NAME   │
│  - LAST_NAME    │
│  - JOB_TYPE     │
│  - USERNAME     │
│  - PASSWORD     │
│  - SALARY       │
└─────────────────┘
```

---

## 📈 TABLE STATISTICS

| Table | Columns | Current Records | Primary Key |
|-------|---------|-----------------|-------------|
| USER | 14 | 4 | CUSTOMER_ID (TEXT) |
| ADMIN | 12 | 6 | STAFF_ID (TEXT) |
| ROOM_NOS | 4 | 10 | ROOM_ID (INTEGER) |
| ROOM_BOOKING | 7 | 4 | BOOKING_ID (AUTO) |
| FOOD_ITEMS | 7 | 6 | FOOD_ID (AUTO) |
| FOOD_BOOKING | 5 | 2 | FOOD_BOOKING_ID (AUTO) |
| TRANSACTIONS | 6 | 4 | TRANSACTION_ID (AUTO) |
| ADDRESS_PROOF | 7 | 4 | ADDRESS_ID (AUTO) |

**Total Tables:** 8  
**Total Records:** ~40

---

## 🔑 KEY CONSTRAINTS

### Primary Keys
- USER: CUSTOMER_ID (Custom format)
- ADMIN: STAFF_ID (Custom format)
- ROOM_NOS: ROOM_ID
- ROOM_BOOKING: BOOKING_ID (Auto-increment)
- FOOD_ITEMS: FOOD_ID (Auto-increment)
- FOOD_BOOKING: FOOD_BOOKING_ID (Auto-increment)
- TRANSACTIONS: TRANSACTION_ID (Auto-increment)
- ADDRESS_PROOF: ADDRESS_ID (Auto-increment)

### Foreign Keys
- ROOM_BOOKING.CUSTOMER_ID → USER.CUSTOMER_ID
- ROOM_BOOKING.ROOM_ID → ROOM_NOS.ROOM_ID
- FOOD_BOOKING.CUSTOMER_ID → USER.CUSTOMER_ID
- FOOD_BOOKING.FOOD_ID → FOOD_ITEMS.FOOD_ID
- TRANSACTIONS.CUSTOMER_ID → USER.CUSTOMER_ID
- USER.ADDRESS_ID → ADDRESS_PROOF.ADDRESS_ID

---

## 📝 CUSTOM ID FORMATS

### Customer ID Format
```
CS_DDMMYY_XXX_N

CS = Customer prefix
DDMMYY = Date (day, month, year)
XXX = First 3 letters of first name
N = Sequential number

Example: CS_111025_SAN_1
```

### Staff ID Format
```
NNN_DDMMYYJOB_XXX

NNN = Sequential number (001, 002, etc.)
DDMMYY = Date of joining
JOB = Job type (MAN, REC, HOU, CHE)
XXX = First 3 letters of first name

Example: 001_100120MAN_ADM
```

---

## ✅ SCHEMA SUMMARY

**Database:** hotel.db  
**Total Tables:** 8  
**Total Queries:** 39  
**Database Type:** SQLite3  
**Location:** `d:\5th sem\SQL_PROJECT\hotel.db`

**All tables use proper data types and constraints for data integrity!** 🔒
