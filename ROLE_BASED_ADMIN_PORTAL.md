# Role-Based Admin Portal

## ✅ Feature Added: Role-Based Access Control

Admins now see different options based on their job type:
- **Chefs** → Food Management (Add/Edit/Delete food items)
- **Other Roles** → Customer Profile, Room Booking, Food Booking

---

## 🎯 Features:

### 👨‍🍳 For Chefs:
- ✅ **Food Management** portal
- ✅ Add new food items
- ✅ Edit existing items
- ✅ Delete items
- ✅ Set meal availability (Breakfast/Lunch/Dinner)
- ✅ Set status (Available/Not Available)
- ✅ Update prices

### 👥 For Other Staff (Manager, Receptionist, etc.):
- ✅ Customer Profile
- ✅ Room Booking
- ✅ Food Booking
- ✅ Profile Edit

---

## 📋 Food Management Features:

### Add New Food Item:
- Item name
- Price
- Breakfast availability (Yes/No)
- Lunch availability (Yes/No)
- Dinner availability (Yes/No)
- Status (Available/Not Available)

### Edit Food Item:
- Click Edit button on any item
- Modify any field
- Save changes

### Delete Food Item:
- Click Delete button
- Confirmation prompt
- Item removed from database

---

## 🔐 Login Credentials:

### Chef Account:
- **Username:** `ram.charan`
- **Password:** `ram123`
- **Job Type:** Chef
- **Access:** Food Management only

### Manager Account:
- **Username:** `admin_ajay`
- **Password:** `admin123`
- **Job Type:** Manager
- **Access:** All features (Customer, Room, Food Booking)

---

## 🎨 UI Display:

### Chef Dashboard:
```
┌─────────────────────────────────────┐
│ Welcome to the Hotel, Ram Charan    │
│ Chef • Staff ID: 006_230520CHE_RAM  │
│                                     │
│ ┌─────────────────────────────────┐ │
│ │  👨‍🍳 Food Management            │ │
│ │  Add, edit, and manage food     │ │
│ │  items with availability        │ │
│ └─────────────────────────────────┘ │
└─────────────────────────────────────┘
```

### Manager Dashboard:
```
┌─────────────────────────────────────┐
│ Welcome to the Hotel, Admin Ajay    │
│ Manager • Staff ID: 001_...         │
│                                     │
│ ┌───────┐  ┌───────┐  ┌───────┐   │
│ │ 👤    │  │ 🛏️    │  │ 🍽️    │   │
│ │Customer│  │ Room  │  │ Food  │   │
│ │Profile │  │Booking│  │Booking│   │
│ └───────┘  └───────┘  └───────┘   │
└─────────────────────────────────────┘
```

---

## 🔧 Technical Implementation:

### Backend Endpoints:

**POST /food-items**
```json
{
  "items": "Pasta",
  "price": 180,
  "breakfast": "No",
  "lunch": "Yes",
  "dinner": "Yes",
  "status": "Yes"
}
```

**PUT /food-items/{food_id}**
```json
{
  "items": "Pasta",
  "price": 200,
  "breakfast": "No",
  "lunch": "Yes",
  "dinner": "Yes",
  "status": "Yes"
}
```

**DELETE /food-items/{food_id}**
- Returns success message

### Frontend Components:

**FoodManagement.tsx:**
- Add form with all fields
- Edit functionality
- Delete with confirmation
- List all food items
- Color-coded meal badges

**AdminDashboard.tsx:**
- Role-based rendering
- Conditional display based on `job_type`
- Chef sees Food Management
- Others see Customer/Room/Food Booking

---

## 🧪 Testing:

### Test Chef Access:
1. Login as Ram Charan
   - Username: `ram.charan`
   - Password: `ram123`
2. See "Food Management" card
3. Click to open
4. Add new food item
5. Edit existing item
6. Delete item

### Test Manager Access:
1. Login as Admin Ajay
   - Username: `admin_ajay`
   - Password: `admin123`
2. See Customer Profile, Room Booking, Food Booking
3. No Food Management option

---

## 📊 Example Workflow:

### Chef adds new food item:
1. Login as Chef
2. Click "Food Management"
3. Click "Add New Food Item"
4. Fill in details:
   - Item: "Pasta"
   - Price: 180
   - Breakfast: No
   - Lunch: Yes
   - Dinner: Yes
   - Status: Yes
5. Click "Add"
6. ✅ Item added to database

### Chef edits food item:
1. Find item in list
2. Click "Edit" button
3. Modify price to 200
4. Change status to "No"
5. Click "Update"
6. ✅ Item updated

---

## ✅ Summary:

**Role-Based Admin Portal Complete!**

**Chefs can:**
- ✅ Add new food items
- ✅ Edit existing items
- ✅ Delete items
- ✅ Set meal availability
- ✅ Update prices and status

**Other staff can:**
- ✅ Manage customers
- ✅ Book rooms
- ✅ Book food for customers

**Security:**
- ✅ Role-based access control
- ✅ Different dashboards per role
- ✅ Chefs cannot access customer/room data
- ✅ Other staff cannot modify food items

**Perfect separation of concerns!** 👨‍🍳🏨
