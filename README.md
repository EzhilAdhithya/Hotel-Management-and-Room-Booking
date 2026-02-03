# StayEasy Hotel Management System

A full-stack hotel management application with admin dashboard, customer management, and room booking features.

## Tech Stack

- **Backend**: FastAPI + SQLite
- **Frontend**: React + TypeScript + Vite + TailwindCSS + shadcn/ui
- **Database**: SQLite (`hotel.db`)

## Project Structure

```
SQL_PROJECT/
├── hotel.db                    # SQLite database
├── backend/
│   ├── main.py                # FastAPI server
│   └── requirements.txt       # Python dependencies
└── stayeasy-hero-ux/          # React frontend
    ├── src/
    │   ├── pages/
    │   │   ├── Index.tsx           # Home page
    │   │   ├── AdminLogin.tsx      # Admin login
    │   │   └── AdminDashboard.tsx  # Admin dashboard
    │   ├── components/
    │   │   └── admin/
    │   │       ├── CustomerProfile.tsx    # View customer details
    │   │       └── RoomBookingForm.tsx    # Create room bookings
    │   └── lib/
    │       └── api.ts             # API client
    └── package.json
```

## Setup & Run

### 1. Backend Setup

```bash
# Install Python dependencies
cd "d:\5th sem\SQL_PROJECT"
python -m pip install -r backend/requirements.txt

# Start the FastAPI server
uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
```

The backend will run at: **http://127.0.0.1:8000**

### 2. Frontend Setup

```bash
# Navigate to frontend directory
cd "d:\5th sem\SQL_PROJECT\stayeasy-hero-ux"

# Install dependencies (if not already installed)
npm install

# Start the development server
npm run dev
```

The frontend will run at: **http://localhost:5173**

## Features

### Customer Booking Flow
1. **Home Page** (`/`): Hero section with booking widget
   - Select check-in and check-out dates
   - Choose number of guests
   - Click Search to proceed

2. **Room Search** (`/room-search`): Browse and select rooms
   - **Standard Room**: ₹2,000/night - Basic amenities
   - **Deluxe Room**: ₹4,000/night - Premium amenities
   - **Suite**: ₹6,000/night - Luxury suite with living area
   - Select number of rooms for each type
   - View total price per day
   - Proceed to customer details

3. **Customer Details** (`/customer-details`): Enter personal information
   - Full name, date of birth, email
   - Phone numbers (primary + alternate)
   - Number of members
   - Complete address
   - ID proof (Aadhar/Passport/Driving License/Voter ID)
   - Proceed to payment

4. **Payment** (`/payment`): Complete the transaction
   - View booking summary with total amount
   - Select payment method:
     - **Credit Card**: Enter card number, expiry, CVV
     - **Debit Card**: Enter card number, expiry, CVV
     - **GPay**: Enter UPI ID
   - Confirm payment

5. **Booking Confirmation** (`/booking-confirmation`): Success page
   - Display booking ID
   - Show next steps
   - Return to home

### Admin Features
- **Admin Login** (`/admin/login`): Secure authentication
  - Test credentials from database:
    - Username: `admin_ajay` / Password: `pass123`
    - Username: `banu_s` / Password: `pass456`
    - Username: `darshan_s` / Password: `pass789`

- **Admin Dashboard** (`/admin/dashboard`):
  - View admin profile (salary, DOB, joining date, job type, phone, email)
  - **Customer Profile Viewer**: Search by customer ID to view:
    - Name, DOB, Email, Phone numbers, Status, Number of members
  - **Room Booking Form**: Create bookings for customers
    - Select customer ID
    - Choose from available rooms
    - Set entry/exit dates and times
    - Automatically updates room status to "Occupied"

## API Endpoints

### Health & Utility
- `GET /health` - Check API and database status
- `GET /tables` - List all database tables
- `GET /table/{name}` - View table contents

### Admin
- `POST /admin/login` - Admin authentication
  - Body: `{ "username": "admin_ajay", "password": "pass123" }`

### Customers
- `GET /customers` - List all customers
- `GET /customers/{customer_id}` - Get customer details

### Rooms
- `GET /rooms/available` - List available rooms

### Bookings
- `POST /room-bookings` - Create room booking
  - Body: `{ "customer_id": 101, "room_id": 203, "entry_date": "2025-10-15", "exit_date": "2025-10-20", "entry_time": "14:00", "exit_time": "11:00" }`

## Database Schema

### ADMIN Table
- STAFF_ID, NAME, DATE_OF_BIRTH, DATE_OF_JOINING, JOB_TYPE, SALARY, USERNAME, PASSWORD, EMAIL, PHONE_NO_1, PHONE_NO_2

### USER Table (Customers)
- CUSTOMER_ID, NAME, DATE_OF_BIRTH, EMAIL_ID, PHONE_NO_1, PHONE_NO_2, STATUS, NO_OF_MEMBERS, ADDRESS_ID

### ROOM_NOS Table
- ROOM_ID, PRICE, TYPE, STATUS

### ROOM_BOOKING Table
- BOOKING_ID, CUSTOMER_ID, ROOM_ID, ENTRY_DATE, EXIT_DATE, ENTRY_TIME, EXIT_TIME

## Sample Data

The database includes sample data:
- **Admins**: 5 staff members (IDs 1-5)
- **Customers**: 5 customers (IDs 101-105)
- **Rooms**: 5 rooms (IDs 201, 202, 203, 301, 302)
- **Bookings**: Several existing bookings

## Development Notes

- Backend runs on port **8000**
- Frontend runs on port **5173**
- CORS is configured to allow frontend-backend communication
- Admin sessions are stored in `sessionStorage`
- Room status automatically updates when bookings are created

## Troubleshooting

1. **Backend won't start**: Ensure Python 3.7+ is installed and dependencies are installed
2. **Frontend errors**: Run `npm install` in the `stayeasy-hero-ux` directory
3. **Database not found**: Ensure `hotel.db` exists in the project root
4. **CORS errors**: Verify backend is running on port 8000 and frontend on 5173

## Project Documentation

This project includes comprehensive documentation in the following files:

- **`DATABASE_SCHEMA.md`** - Complete database schema and table structures
- **`ALL_SQL_QUERIES.md`** - All SQL queries used in the project
- **`MIGRATION_GUIDE.md`** - Database migration instructions
- **`FOOD_BOOKING_FEATURE.md`** - Food booking system documentation
- **`ROLE_BASED_ADMIN_PORTAL.md`** - Admin portal role management
- **`ADMIN_PROFILE_EDIT.md`** - Admin profile editing features
- **`CUSTOMER_CHECKOUT.md`** - Customer checkout process
- **`SQL_QUERIES_LOCATION.md`** - Location and usage of SQL queries

## Database Utilities

The project includes several Python utility scripts for database management:

- **`add_admin_auto_id.py`** - Add admin with auto-generated ID
- **`migrate_*.py`** - Database migration scripts
- **`test_*.py`** - Test scripts for various features
- **`verify_*.py`** - Database verification utilities
- **`view_database_schema.py`** - View complete database schema

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Contact

For any queries or support, please open an issue in the GitHub repository.
