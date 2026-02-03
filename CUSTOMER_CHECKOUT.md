# Customer Checkout Feature

## ✅ Feature Added: Customer Checkout in Admin Portal

Admins can now check out customers, which automatically:
- Updates customer status to "Checked Out"
- Frees up all booked rooms (sets to "Available")
- Records checkout date and time
- Updates room booking exit time

---

## 🎯 What Happens on Checkout:

### 1. Customer Status Updated
- Status changed from "Registered" → "Checked Out"
- Exit date recorded in USER table

### 2. Rooms Freed
- All rooms booked by customer set to "Available"
- Room status updated in ROOM_NOS table

### 3. Booking Records Updated
- Exit time recorded in ROOM_BOOKING table
- Exit date updated
- Booking marked as complete

---

## 📋 How to Use:

### Step 1: Login to Admin Dashboard
```
URL: http://localhost:3000/admin/login
Credentials: admin_ajay / pass123
```

### Step 2: Access Customer Profile
- Click on "Customer Profile" card
- Enter customer ID
- Click "Search"

### Step 3: Checkout Customer
- Customer details will be displayed
- If customer is not already checked out, you'll see a **"Customer Checkout"** section
- Click **"Checkout Customer"** button
- Confirm the action in the dialog
- Customer will be checked out immediately

### Step 4: Verification
- Customer status updates to "Checked Out"
- Success message shows number of rooms freed
- Rooms are now available for new bookings

---

## 🔧 Technical Implementation:

### Frontend Component:
**File:** `src/components/admin/CustomerCheckout.tsx`

**Features:**
- Warning message about checkout consequences
- Confirmation dialog before checkout
- Success/error notifications
- Automatic refresh after checkout

### Backend Endpoint:
**Endpoint:** `POST /customer/checkout`

**Request:**
```json
{
  "customer_id": "CS_111025_SAN_1"
}
```

**Response:**
```json
{
  "success": true,
  "customer_id": "CS_111025_SAN_1",
  "customer_name": "SANJAY KUMAR",
  "rooms_freed": 2,
  "checkout_time": "2025-10-11 15:30:45",
  "message": "Customer SANJAY KUMAR checked out successfully"
}
```

---

## 🗄️ Database Updates:

### 1. USER Table:
```sql
UPDATE USER 
SET STATUS = 'Checked Out', EXIT_DATE = CURRENT_DATE
WHERE CUSTOMER_ID = ?
```

### 2. ROOM_NOS Table:
```sql
UPDATE ROOM_NOS 
SET STATUS = 'Available'
WHERE ROOM_ID IN (
  SELECT ROOM_ID FROM ROOM_BOOKING WHERE CUSTOMER_ID = ?
)
```

### 3. ROOM_BOOKING Table:
```sql
UPDATE ROOM_BOOKING 
SET EXIT_TIME = CURRENT_TIME, EXIT_DATE = CURRENT_DATE
WHERE CUSTOMER_ID = ? AND EXIT_TIME IS NULL
```

---

## 🎨 UI Features:

### Checkout Card:
- **Orange theme** to indicate important action
- **Warning icon** with consequences list
- **Confirmation dialog** to prevent accidental checkout

### What's Shown:
- Customer name and ID
- List of actions that will occur
- Confirmation required before proceeding

### After Checkout:
- Success toast notification
- Customer profile refreshes automatically
- Checkout section disappears (already checked out)

---

## 🔐 Security & Validation:

### Backend Validations:
- ✅ Customer ID required
- ✅ Customer must exist in database
- ✅ Cannot checkout already checked-out customer
- ✅ All database operations are atomic (transaction)

### Error Handling:
- Customer not found → 404 error
- Already checked out → 400 error
- Database error → 500 error with details

---

## 📊 Example Workflow:

### Scenario: Customer SANJAY checks out

**Initial State:**
- Customer: CS_111025_SAN_1 (Status: Registered)
- Rooms: 204 (Single), 206 (Double) - Both Occupied

**Admin Actions:**
1. Search for customer CS_111025_SAN_1
2. Click "Checkout Customer"
3. Confirm in dialog

**Result:**
- ✅ Customer status: Checked Out
- ✅ Exit date: 2025-10-11
- ✅ Exit time: 15:30:45
- ✅ Room 204: Available
- ✅ Room 206: Available
- ✅ Rooms freed: 2

---

## 🧪 Testing:

### Test the Feature:

1. **Start Backend:**
   ```powershell
   cd "d:\5th sem\SQL_PROJECT"
   python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
   ```

2. **Start Frontend:**
   ```powershell
   cd "d:\5th sem\SQL_PROJECT\stayeasy-hero-ux"
   npm run dev
   ```

3. **Test Checkout:**
   - Login to admin portal
   - Search for a customer
   - Click checkout
   - Verify success message

### Test via Script:
```powershell
python test_checkout.py
```

This will:
- Show current customers
- Test checkout API
- Verify database changes
- Display before/after status

---

## 📝 Files Modified:

### Frontend:
- ✅ `src/components/admin/CustomerCheckout.tsx` (NEW)
- ✅ `src/components/admin/CustomerProfile.tsx` (UPDATED)

### Backend:
- ✅ `backend/main.py` (UPDATED)
  - Added `/customer/checkout` endpoint

### Testing:
- ✅ `test_checkout.py` (NEW)

---

## 🎯 Business Logic:

### When to Checkout:
- Customer is leaving the hotel
- Customer has completed their stay
- Customer wants to end booking early

### What Gets Updated:
1. **Customer Record:**
   - Status → "Checked Out"
   - Exit date → Current date

2. **Room Bookings:**
   - Exit time → Current time
   - Exit date → Current date

3. **Room Availability:**
   - All customer's rooms → "Available"
   - Ready for new bookings

---

## ✨ Benefits:

1. **Automated Process**: No manual room status updates needed
2. **Instant Availability**: Rooms immediately available after checkout
3. **Accurate Records**: Exit time/date automatically recorded
4. **Audit Trail**: Complete checkout history maintained
5. **Error Prevention**: Confirmation dialog prevents mistakes
6. **User-Friendly**: Clear UI with helpful messages

---

## 🔄 Future Enhancements (Optional):

- Generate checkout receipt/invoice
- Email checkout confirmation to customer
- Calculate final bill with room charges
- Add checkout notes/comments
- Partial checkout (some rooms only)
- Checkout history report
- Undo checkout functionality

---

## ⚠️ Important Notes:

1. **Cannot Undo**: Checkout action cannot be reversed
2. **All Rooms**: All rooms booked by customer are freed
3. **Immediate Effect**: Changes apply instantly
4. **Status Check**: Won't show checkout option if already checked out
5. **Confirmation Required**: Must confirm in dialog before proceeding

---

## ✅ Summary:

**Customer Checkout Feature is Complete!**

Admins can now:
- ✅ Search for customers by ID
- ✅ View customer details and booking info
- ✅ Checkout customers with one click
- ✅ Automatically free up rooms
- ✅ Record checkout date/time
- ✅ Update customer status

**All changes are saved to the database immediately!** 🎉
