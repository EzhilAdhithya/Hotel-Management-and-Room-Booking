# Food Booking Feature

## ✅ Feature Added: Food Booking in Admin Portal

Admins can now book food items for customers with:
- Multiple food item selection
- Same item multiple times (quantity)
- Number of days
- Automatic price calculation

---

## 🎯 Features:

### 1. Food Item Selection:
- ✅ Browse all available food items
- ✅ Add items to cart with one click
- ✅ Select same item multiple times
- ✅ Shows item name and price

### 2. Shopping Cart:
- ✅ View all selected items
- ✅ Adjust quantity (+/- buttons)
- ✅ Remove items from cart
- ✅ Real-time price calculation

### 3. Booking Details:
- ✅ Enter customer ID (alphanumeric)
- ✅ Set number of days
- ✅ Automatic total calculation
- ✅ Shows subtotal and final total

---

## 📋 How to Use:

### Step 1: Access Food Booking
- Login to admin dashboard
- Click **"Food Booking"** card

### Step 2: Enter Customer Details
- Enter customer ID (e.g., `CS_111025_SAN_1`)
- Set number of days (e.g., `3`)

### Step 3: Select Food Items
- Click **"Add"** button on desired items
- Items appear in cart below
- Use +/- to adjust quantity
- Click X to remove item

### Step 4: Review & Book
- Check cart summary
- View total price
- Click **"Book Food"** button
- Success message shows booking details

---

## 🎨 UI Components:

### Food Items Grid:
```
┌─────────────────────────┐
│ Idly              ₹80   │  [Add]
│ Dosa              ₹120  │  [Add]
│ Biryani           ₹250  │  [Add]
│ Coffee            ₹60   │  [Add]
└─────────────────────────┘
```

### Shopping Cart:
```
┌─────────────────────────────────────┐
│ Selected Items (4 items)            │
├─────────────────────────────────────┤
│ Idly                                │
│ ₹80 × 2 = ₹160      [-] 2 [+] [X]  │
│                                     │
│ Dosa                                │
│ ₹120 × 1 = ₹120     [-] 1 [+] [X]  │
├─────────────────────────────────────┤
│ Subtotal:                    ₹280   │
│ Days:                        × 3    │
│ Total:                       ₹840   │
└─────────────────────────────────────┘
```

---

## 🔧 Technical Implementation:

### Frontend Component:
**File:** `src/components/admin/FoodBooking.tsx`

**Features:**
- Shopping cart state management
- Add/remove/adjust quantity
- Real-time price calculation
- Batch booking creation

### Backend Endpoints:

**1. GET /food-items**
```json
[
  {
    "FOOD_ID": 501,
    "ITEMS": "Idly",
    "PRICE": 80.0,
    "AVAILABILITY": "Yes",
    "STATUS": null
  }
]
```

**2. POST /food-bookings**
```json
{
  "customer_id": "CS_111025_SAN_1",
  "food_id": 501,
  "quantity": 2,
  "no_of_days": 3,
  "food_payment": 480
}
```

---

## 💾 Database Updates:

### FOOD_BOOKING Table:
```sql
INSERT INTO FOOD_BOOKING (CUSTOMER_ID, FOOD_ID, NO_OF_DAYS, FOOD_PAYMENT)
VALUES (?, ?, ?, ?)
```

**Note:** Multiple rows inserted based on quantity
- Quantity 2 = 2 separate INSERT statements
- Each with proportional payment

---

## 📊 Example Workflow:

### Scenario: Book food for customer staying 3 days

**Step 1:** Enter Details
- Customer ID: `CS_111025_SAN_1`
- Days: `3`

**Step 2:** Select Items
- Add Idly (₹80) - Quantity: 2
- Add Dosa (₹120) - Quantity: 1
- Add Coffee (₹60) - Quantity: 3

**Step 3:** Calculate
- Idly: ₹80 × 2 = ₹160
- Dosa: ₹120 × 1 = ₹120
- Coffee: ₹60 × 3 = ₹180
- **Subtotal:** ₹460
- **Days:** × 3
- **Total:** ₹1,380

**Step 4:** Book
- Creates 6 bookings (2+1+3)
- Total payment: ₹1,380
- Success message displayed

---

## ✅ Validation:

### Frontend:
- ✅ Customer ID required
- ✅ At least one item in cart
- ✅ Number of days > 0
- ✅ Prevents empty bookings

### Backend:
- ✅ Customer must exist
- ✅ Food item must exist
- ✅ Food item must be available
- ✅ Validates all required fields

---

## 🎯 Benefits:

1. **Multiple Items**: Book several items at once
2. **Quantity Control**: Same item multiple times
3. **Duration**: Set number of days
4. **Visual Cart**: See all selections before booking
5. **Price Transparency**: Real-time total calculation
6. **Easy Adjustments**: Add/remove items easily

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

3. **Test Workflow:**
   - Login to admin dashboard
   - Click "Food Booking"
   - Enter customer ID
   - Add multiple items
   - Adjust quantities
   - Book food
   - Verify success message

---

## 📝 Files Created/Modified:

### Frontend:
- ✅ `src/components/admin/FoodBooking.tsx` (NEW)
- ✅ `src/pages/AdminDashboard.tsx` (UPDATED)

### Backend:
- ✅ `backend/main.py` (UPDATED)
  - Added `/food-items` endpoint
  - Added `/food-bookings` endpoint

---

## 🎉 Summary:

**Food Booking Feature Complete!**

Admins can now:
- ✅ View all available food items
- ✅ Add multiple items to cart
- ✅ Select same item multiple times
- ✅ Set booking duration (days)
- ✅ See real-time price calculation
- ✅ Create bookings for customers
- ✅ Adjust quantities before booking

**Complete food ordering system integrated into admin portal!** 🍽️
