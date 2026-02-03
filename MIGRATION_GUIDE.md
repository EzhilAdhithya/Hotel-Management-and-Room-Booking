# Customer ID Migration Guide

## Custom Customer ID Format

The system now generates custom customer IDs in the format:
```
CS_DDMMYY_XXX_N
```

### Format Breakdown:
- **CS**: Customer prefix
- **DDMMYY**: Current date (Day-Month-Year)
- **XXX**: First 3 letters of customer name (uppercase)
- **N**: Time preference (sequential number for bookings on the same day)

### Examples:
- Customer "SANJAY" booking on 10th October 2025 (1st booking of the day):
  ```
  CS_101025_SAN_1
  ```
- Customer "PRIYA" booking on 10th October 2025 (2nd booking of the day):
  ```
  CS_101025_PRI_2
  ```
- Customer "JOHN SMITH" booking on 15th November 2025 (1st booking):
  ```
  CS_151125_JOH_1
  ```

## Migration Steps

### ⚠️ IMPORTANT: Backup First!

The migration script automatically creates a backup, but you can manually backup:
```powershell
cd "d:\5th sem\SQL_PROJECT"
copy hotel.db hotel_backup_manual.db
```

### Step 1: Run Migration Script

```powershell
cd "d:\5th sem\SQL_PROJECT"
python migrate_customer_id.py
```

This script will:
1. ✅ Create a timestamped backup of `hotel.db`
2. ✅ Change `CUSTOMER_ID` from `INTEGER` to `TEXT` in USER table
3. ✅ Update all related tables (ROOM_BOOKING, FOOD_BOOKING, TRANSACTIONS)
4. ✅ Preserve all existing data (converts old integer IDs to text)
5. ✅ Maintain all foreign key relationships

### Step 2: Restart Backend Server

After migration, restart your backend:
```powershell
# Stop the current server (Ctrl+C)
# Then restart:
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
```

### Step 3: Test New Customer ID Format

1. Go to the frontend: http://localhost:5173
2. Complete a booking with a test customer
3. Check the confirmation page - you should see the new format: `CS_DDMMYY_XXX_N`
4. Verify in database:
   ```powershell
   python verify_booking.py
   ```

## What Changed

### Database Schema
- **USER.CUSTOMER_ID**: `INTEGER PRIMARY KEY` → `TEXT PRIMARY KEY`
- **ROOM_BOOKING.CUSTOMER_ID**: `INTEGER` → `TEXT`
- **FOOD_BOOKING.CUSTOMER_ID**: `INTEGER` → `TEXT`
- **TRANSACTIONS.CUSTOMER_ID**: `INTEGER` → `TEXT`

### Backend (main.py)
- Added `generate_customer_id()` function
- Modified `/customer-booking` endpoint to generate custom IDs
- Updated `CustomerResponse` model: `customer_id: int` → `customer_id: str`
- Updated `RoomBookingRequest` model: `customer_id: int` → `customer_id: str`

### Frontend
- Updated TypeScript interfaces to expect `string` customer IDs
- Modified `CustomerProfile.tsx` interface
- Modified `Payment.tsx` response type

## Existing Data

All existing customer IDs (101, 102, 103, etc.) are automatically converted to text format ("101", "102", "103") during migration. They will continue to work normally.

New bookings will use the custom format: `CS_DDMMYY_XXX_N`

## Rollback (If Needed)

If you need to rollback:
1. Stop the backend server
2. Delete `hotel.db`
3. Restore from backup:
   ```powershell
   copy hotel_backup_YYYYMMDD_HHMMSS.db hotel.db
   ```
4. Restart the backend

## Verification

After migration, verify everything works:

```powershell
# Check database structure
python inspect_db.py

# Make a test booking
# Then verify the new customer ID format
python verify_booking.py
```

You should see output like:
```
📋 LATEST CUSTOMER:
  Customer ID: CS_101025_SAN_1
  Name: SANJAY
  ...
```

## Support

If you encounter any issues:
1. Check that the backup was created successfully
2. Verify the backend server restarted after migration
3. Check backend logs for any errors
4. Ensure all Python dependencies are installed
