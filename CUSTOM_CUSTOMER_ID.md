# Custom Customer ID Implementation

## 🎯 Format: `CS_DDMMYY_XXX_N`

### Example:
**Customer Name:** SANJAY  
**Booking Date:** 10th October 2025  
**Time Preference:** 1st booking of the day  
**Generated ID:** `CS_101025_SAN_1`

---

## 🚀 Quick Start

### 1. Run Migration (One-Time Setup)
```powershell
cd "d:\5th sem\SQL_PROJECT"
python migrate_customer_id.py
```
✅ This backs up your database and converts CUSTOMER_ID to TEXT format

### 2. Restart Backend
```powershell
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
```

### 3. Test It!
- Go to http://localhost:5173
- Complete a booking
- See the new customer ID format on confirmation page

---

## 📋 How It Works

### ID Generation Logic:
1. **CS**: Fixed prefix for "Customer"
2. **DDMMYY**: Current date (10/10/25 → 101025)
3. **XXX**: First 3 letters of name (SANJAY → SAN)
4. **N**: Sequential number (1st booking today = 1, 2nd = 2, etc.)

### Examples:
| Customer Name | Date | Booking # | Generated ID |
|--------------|------|-----------|--------------|
| SANJAY | 10/10/25 | 1st | CS_101025_SAN_1 |
| PRIYA SINGH | 10/10/25 | 2nd | CS_101025_PRI_2 |
| JOHN SMITH | 15/11/25 | 1st | CS_151125_JOH_1 |
| RAJ | 15/11/25 | 2nd | CS_151125_RAJ_2 |

---

## 🔍 Verification

### Check Latest Booking:
```powershell
python verify_booking.py
```

### Expected Output:
```
📋 LATEST CUSTOMER:
  Customer ID: CS_101025_SAN_1
  Name: SANJAY
  Email: sanjay@email.com
  ...
```

---

## 📁 Files Modified

### Backend:
- ✅ `backend/main.py` - Added `generate_customer_id()` function
- ✅ Updated API models to use `str` instead of `int`

### Frontend:
- ✅ `src/components/admin/CustomerProfile.tsx` - Updated interface
- ✅ `src/pages/Payment.tsx` - Updated response type

### Database:
- ✅ USER table: CUSTOMER_ID changed from INTEGER to TEXT
- ✅ ROOM_BOOKING, FOOD_BOOKING, TRANSACTIONS tables updated

---

## ✨ Features

### Automatic Generation:
- No manual ID entry required
- Unique IDs guaranteed per day
- Human-readable format

### Date-Based:
- Easy to identify when customer registered
- Helps with daily booking tracking

### Name-Based:
- Quick customer identification
- First 3 letters make it memorable

### Sequential:
- Time preference tracked automatically
- Multiple bookings on same day handled

---

## 🛡️ Safety

- ✅ **Automatic Backup**: Migration creates timestamped backup
- ✅ **Data Preservation**: All existing customer data maintained
- ✅ **Rollback Ready**: Can restore from backup if needed

---

## 📞 Admin Features

Admins can still search customers by:
- Custom ID (e.g., CS_101025_SAN_1)
- Old numeric ID (e.g., 101, 102)
- Both formats work seamlessly!

---

## 🎉 Benefits

1. **Professional Format**: Looks more business-like than simple numbers
2. **Date Tracking**: Know when customer registered at a glance
3. **Name Recognition**: Easier to identify customers
4. **Scalable**: Handles unlimited bookings per day
5. **Unique**: No duplicate IDs possible

---

## Need Help?

See detailed instructions in: `MIGRATION_GUIDE.md`
