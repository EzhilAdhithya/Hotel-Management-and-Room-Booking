from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from typing import List, Dict, Any, Optional
from pydantic import BaseModel
import sqlite3
from pathlib import Path
from datetime import date, time, datetime

app = FastAPI(title="StayEasy API", version="0.1.0")

# Allow all localhost origins for development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins in development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Resolve DB path relative to this file: project_root/hotel.db
DB_PATH = Path(__file__).resolve().parents[1] / "hotel.db"


def get_conn() -> sqlite3.Connection:
    if not DB_PATH.exists():
        raise HTTPException(status_code=500, detail=f"Database not found at {DB_PATH}")
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


@app.get("/health")
def health() -> Dict[str, Any]:
    return {"status": "ok", "db_exists": DB_PATH.exists(), "db_path": str(DB_PATH)}


@app.get("/tables", response_model=List[str])
def list_tables() -> List[str]:
    try:
        with get_conn() as conn:
            cur = conn.execute(
                """
                SELECT name FROM sqlite_master
                WHERE type='table' AND name NOT LIKE 'sqlite_%'
                ORDER BY name
                """
            )
            return [row[0] for row in cur.fetchall()]
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/table/{name}")
def fetch_table(name: str, limit: int = 50, offset: int = 0) -> Dict[str, Any]:
    if limit < 1 or limit > 1000:
        raise HTTPException(status_code=400, detail="limit must be between 1 and 1000")
    if offset < 0:
        raise HTTPException(status_code=400, detail="offset must be >= 0")

    try:
        with get_conn() as conn:
            # validate table exists to avoid SQL injection on identifier
            cur = conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
                (name,),
            )
            if cur.fetchone() is None:
                raise HTTPException(status_code=404, detail=f"Table '{name}' not found")

            # get columns
            cols_cur = conn.execute(f"PRAGMA table_info({name})")
            columns = [row[1] for row in cols_cur.fetchall()]

            data_cur = conn.execute(
                f"SELECT * FROM {name} LIMIT ? OFFSET ?",
                (limit, offset),
            )
            rows = [dict(row) for row in data_cur.fetchall()]

            count_cur = conn.execute(f"SELECT COUNT(*) as cnt FROM {name}")
            total = count_cur.fetchone()[0]

            return {"table": name, "columns": columns, "total": total, "rows": rows}
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))


# ===========================
# ADMIN AUTH & ENDPOINTS
# ===========================

class LoginRequest(BaseModel):
    username: str
    password: str


class AdminResponse(BaseModel):
    staff_id: str  # Changed to str for custom format
    first_name: str
    last_name: str
    date_of_birth: Optional[str]
    date_of_joining: Optional[str]
    job_type: Optional[str]
    salary: Optional[float]
    email: Optional[str]
    phone_no_1: Optional[str]
    phone_no_2: Optional[str]


class CustomerResponse(BaseModel):
    customer_id: str  # Changed to str to support custom format
    first_name: str
    last_name: str
    date_of_birth: Optional[str]
    email_id: Optional[str]
    phone_no_1: Optional[str]
    phone_no_2: Optional[str]
    status: Optional[str]
    no_of_members: Optional[int]


class RoomBookingRequest(BaseModel):
    customer_id: str  # Changed to str to support custom format
    room_id: int
    entry_date: str
    exit_date: str
    entry_time: Optional[str] = None
    exit_time: Optional[str] = None

@app.post("/admin/login")
def admin_login(req: LoginRequest) -> AdminResponse:
    try:
        with get_conn() as conn:
            cur = conn.execute(
                "SELECT STAFF_ID, FIRST_NAME, LAST_NAME, DATE_OF_BIRTH, DATE_OF_JOINING, JOB_TYPE, SALARY, EMAIL, PHONE_NO_1, PHONE_NO_2 FROM ADMIN WHERE USERNAME = ? AND PASSWORD = ?",
                (req.username, req.password),
            )
            row = cur.fetchone()
            if row is None:
                raise HTTPException(status_code=401, detail="Invalid credentials")
            
            return AdminResponse(
                staff_id=row[0],
                first_name=row[1],
                last_name=row[2],
                date_of_birth=row[3],
                date_of_joining=row[4],
                job_type=row[5],
                salary=row[6],
                email=row[7],
                phone_no_1=row[8],
                phone_no_2=row[9],
            )
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/admin/update-profile")
def update_admin_profile(data: Dict[str, Any]) -> AdminResponse:
    """Update admin profile information (email and phone numbers only)"""
    try:
        staff_id = data.get("staff_id")
        email = data.get("email")
        phone_no_1 = data.get("phone_no_1")
        phone_no_2 = data.get("phone_no_2")
        
        if not staff_id:
            raise HTTPException(status_code=400, detail="Staff ID is required")
        
        with get_conn() as conn:
            # Update admin profile
            conn.execute(
                """
                UPDATE ADMIN 
                SET EMAIL = ?, PHONE_NO_1 = ?, PHONE_NO_2 = ?
                WHERE STAFF_ID = ?
                """,
                (email, phone_no_1, phone_no_2, staff_id),
            )
            conn.commit()
            
            # Fetch updated admin data
            cur = conn.execute(
                "SELECT STAFF_ID, FIRST_NAME, LAST_NAME, DATE_OF_BIRTH, DATE_OF_JOINING, JOB_TYPE, SALARY, EMAIL, PHONE_NO_1, PHONE_NO_2 FROM ADMIN WHERE STAFF_ID = ?",
                (staff_id,),
            )
            row = cur.fetchone()
            
            if row is None:
                raise HTTPException(status_code=404, detail="Admin not found")
            
            return AdminResponse(
                staff_id=row[0],
                first_name=row[1],
                last_name=row[2],
                date_of_birth=row[3],
                date_of_joining=row[4],
                job_type=row[5],
                salary=row[6],
                email=row[7],
                phone_no_1=row[8],
                phone_no_2=row[9],
            )
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/customers/checkin")
def checkin_customer(data: Dict[str, Any]) -> Dict[str, Any]:
    """Check-in customer: update status to Checked-In"""
    try:
        customer_id = data.get("customer_id")
        
        if not customer_id:
            raise HTTPException(status_code=400, detail="Customer ID is required")
        
        with get_conn() as conn:
            # Verify customer exists
            cur = conn.execute(
                "SELECT CUSTOMER_ID, FIRST_NAME, LAST_NAME, STATUS FROM USER WHERE CUSTOMER_ID = ?",
                (customer_id,)
            )
            customer = cur.fetchone()
            
            if customer is None:
                raise HTTPException(status_code=404, detail=f"Customer {customer_id} not found")
            
            current_status = customer[3]
            
            # Check if already checked in
            if current_status == "Checked-In":
                return {
                    "success": False,
                    "message": f"Customer {customer[1]} {customer[2]} is already checked in"
                }
            
            # Update customer status to Checked-In
            conn.execute(
                "UPDATE USER SET STATUS = ? WHERE CUSTOMER_ID = ?",
                ("Checked-In", customer_id)
            )
            conn.commit()
            
            return {
                "success": True,
                "customer_id": customer_id,
                "customer_name": f"{customer[1]} {customer[2]}",
                "message": f"Customer {customer[1]} {customer[2]} checked in successfully"
            }
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/customer/checkout")
def checkout_customer(data: Dict[str, Any]) -> Dict[str, Any]:
    """Checkout customer: update status, free rooms, record exit time"""
    try:
        customer_id = data.get("customer_id")
        
        if not customer_id:
            raise HTTPException(status_code=400, detail="Customer ID is required")
        
        with get_conn() as conn:
            # Check if customer exists
            cur = conn.execute("SELECT CUSTOMER_ID, FIRST_NAME, LAST_NAME, STATUS FROM USER WHERE CUSTOMER_ID = ?", (customer_id,))
            customer = cur.fetchone()
            
            if customer is None:
                raise HTTPException(status_code=404, detail=f"Customer {customer_id} not found")
            
            if customer[2] == "Checked Out":
                raise HTTPException(status_code=400, detail="Customer already checked out")
            
            # Get all rooms booked by this customer
            cur = conn.execute(
                "SELECT ROOM_ID FROM ROOM_BOOKING WHERE CUSTOMER_ID = ?",
                (customer_id,)
            )
            booked_rooms = cur.fetchall()
            rooms_freed = len(booked_rooms)
            
            # Update room status to Available
            for room_row in booked_rooms:
                conn.execute(
                    "UPDATE ROOM_NOS SET STATUS = 'Available' WHERE ROOM_ID = ?",
                    (room_row[0],)
                )
            
            # Update room booking exit time
            from datetime import datetime
            current_time = datetime.now().strftime("%H:%M:%S")
            current_date = datetime.now().strftime("%Y-%m-%d")
            
            conn.execute(
                """
                UPDATE ROOM_BOOKING 
                SET EXIT_TIME = ?, EXIT_DATE = ?
                WHERE CUSTOMER_ID = ? AND EXIT_TIME IS NULL
                """,
                (current_time, current_date, customer_id)
            )
            
            # Update customer status
            conn.execute(
                "UPDATE USER SET STATUS = 'Checked Out', EXIT_DATE = ? WHERE CUSTOMER_ID = ?",
                (current_date, customer_id)
            )
            
            conn.commit()
            
            return {
                "success": True,
                "customer_id": customer_id,
                "customer_name": customer[1],
                "rooms_freed": rooms_freed,
                "checkout_time": f"{current_date} {current_time}",
                "message": f"Customer {customer[1]} checked out successfully"
            }
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/customers/{customer_id}")
def get_customer(customer_id: str) -> Dict[str, Any]:
    try:
        with get_conn() as conn:
            # Get customer details
            cur = conn.execute(
                """
                SELECT CUSTOMER_ID, FIRST_NAME, LAST_NAME, DATE_OF_BIRTH, EMAIL_ID, PHONE_NO_1, 
                       PHONE_NO_2, STATUS, NO_OF_MEMBERS
                FROM USER
                WHERE CUSTOMER_ID = ?
                """,
                (customer_id,),
            )
            row = cur.fetchone()
            if row is None:
                raise HTTPException(status_code=404, detail=f"Customer {customer_id} not found")
            
            # Get booked rooms for this customer
            rooms_cur = conn.execute(
                """
                SELECT rb.ROOM_ID, rn.TYPE, rn.PRICE, rb.ENTRY_DATE, rb.EXIT_DATE
                FROM ROOM_BOOKING rb
                JOIN ROOM_NOS rn ON rb.ROOM_ID = rn.ROOM_ID
                WHERE rb.CUSTOMER_ID = ?
                ORDER BY rb.ENTRY_DATE
                """,
                (customer_id,),
            )
            rooms = [
                {
                    "room_id": r[0],
                    "type": r[1],
                    "price": r[2],
                    "entry_date": r[3],
                    "exit_date": r[4],
                }
                for r in rooms_cur.fetchall()
            ]
            
            return {
                "customer_id": row[0],
                "first_name": row[1],
                "last_name": row[2],
                "date_of_birth": row[3],
                "email_id": row[4],
                "phone_no_1": row[5],
                "phone_no_2": row[6],
                "status": row[7],
                "no_of_members": row[8],
                "rooms": rooms,
            }
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/customers", response_model=List[CustomerResponse])
def list_customers(limit: int = 100) -> List[CustomerResponse]:
    try:
        with get_conn() as conn:
            cur = conn.execute(
                """
                SELECT CUSTOMER_ID, FIRST_NAME, LAST_NAME, DATE_OF_BIRTH, EMAIL_ID, PHONE_NO_1, 
                       PHONE_NO_2, STATUS, NO_OF_MEMBERS
                FROM USER
                LIMIT ?
                """,
                (limit,),
            )
            return [
                CustomerResponse(
                    customer_id=row[0],
                    first_name=row[1],
                    last_name=row[2],
                    date_of_birth=row[3],
                    email_id=row[4],
                    phone_no_1=row[5],
                    phone_no_2=row[6],
                    status=row[7],
                    no_of_members=row[8],
                )
                for row in cur.fetchall()
            ]
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/food-items")
def get_food_items() -> List[Dict[str, Any]]:
    """Get all food items"""
    try:
        with get_conn() as conn:
            cur = conn.execute(
                "SELECT FOOD_ID, ITEMS, PRICE, BREAKFAST, LUNCH, DINNER, STATUS FROM FOOD_ITEMS ORDER BY ITEMS"
            )
            return [
                {
                    "FOOD_ID": row[0],
                    "ITEMS": row[1],
                    "PRICE": row[2],
                    "BREAKFAST": row[3],
                    "LUNCH": row[4],
                    "DINNER": row[5],
                    "STATUS": row[6],
                }
                for row in cur.fetchall()
            ]
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/food-items")
def add_food_item(data: Dict[str, Any]) -> Dict[str, Any]:
    """Add a new food item"""
    try:
        items = data.get("items")
        price = data.get("price")
        breakfast = data.get("breakfast", "No")
        lunch = data.get("lunch", "No")
        dinner = data.get("dinner", "No")
        status = data.get("status", "Yes")
        
        if not items or not price:
            raise HTTPException(status_code=400, detail="Item name and price are required")
        
        with get_conn() as conn:
            cur = conn.execute(
                """
                INSERT INTO FOOD_ITEMS (ITEMS, PRICE, BREAKFAST, LUNCH, DINNER, STATUS)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (items, price, breakfast, lunch, dinner, status)
            )
            conn.commit()
            food_id = cur.lastrowid
            
            return {
                "success": True,
                "food_id": food_id,
                "items": items,
                "message": f"{items} added successfully"
            }
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.put("/food-items/{food_id}")
def update_food_item(food_id: int, data: Dict[str, Any]) -> Dict[str, Any]:
    """Update an existing food item"""
    try:
        items = data.get("items")
        price = data.get("price")
        breakfast = data.get("breakfast")
        lunch = data.get("lunch")
        dinner = data.get("dinner")
        status = data.get("status")
        
        with get_conn() as conn:
            # Check if food item exists
            cur = conn.execute("SELECT FOOD_ID FROM FOOD_ITEMS WHERE FOOD_ID = ?", (food_id,))
            if cur.fetchone() is None:
                raise HTTPException(status_code=404, detail=f"Food item {food_id} not found")
            
            # Update food item
            conn.execute(
                """
                UPDATE FOOD_ITEMS 
                SET ITEMS = ?, PRICE = ?, BREAKFAST = ?, LUNCH = ?, DINNER = ?, STATUS = ?
                WHERE FOOD_ID = ?
                """,
                (items, price, breakfast, lunch, dinner, status, food_id)
            )
            conn.commit()
            
            return {
                "success": True,
                "food_id": food_id,
                "items": items,
                "message": f"{items} updated successfully"
            }
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.delete("/food-items/{food_id}")
def delete_food_item(food_id: int) -> Dict[str, Any]:
    """Delete a food item"""
    try:
        with get_conn() as conn:
            # Check if food item exists
            cur = conn.execute("SELECT ITEMS FROM FOOD_ITEMS WHERE FOOD_ID = ?", (food_id,))
            result = cur.fetchone()
            if result is None:
                raise HTTPException(status_code=404, detail=f"Food item {food_id} not found")
            
            item_name = result[0]
            
            # Delete food item
            conn.execute("DELETE FROM FOOD_ITEMS WHERE FOOD_ID = ?", (food_id,))
            conn.commit()
            
            return {
                "success": True,
                "food_id": food_id,
                "items": item_name,
                "message": f"{item_name} deleted successfully"
            }
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/food-bookings")
def create_food_booking(data: Dict[str, Any]) -> Dict[str, Any]:
    """Create a food booking for a customer"""
    try:
        customer_id = data.get("customer_id")
        food_id = data.get("food_id")
        quantity = data.get("quantity", 1)
        no_of_days = data.get("no_of_days", 1)
        food_payment = data.get("food_payment")
        
        if not customer_id or not food_id:
            raise HTTPException(status_code=400, detail="Customer ID and Food ID are required")
        
        with get_conn() as conn:
            # Verify customer exists
            cur = conn.execute("SELECT CUSTOMER_ID FROM USER WHERE CUSTOMER_ID = ?", (customer_id,))
            if cur.fetchone() is None:
                raise HTTPException(status_code=404, detail=f"Customer {customer_id} not found")
            
            # Verify food item exists and is available
            cur = conn.execute(
                "SELECT FOOD_ID, ITEMS, STATUS FROM FOOD_ITEMS WHERE FOOD_ID = ?",
                (food_id,)
            )
            food = cur.fetchone()
            if food is None:
                raise HTTPException(status_code=404, detail=f"Food item {food_id} not found")
            if food[2] != "Yes":
                raise HTTPException(status_code=400, detail=f"{food[1]} is not available")
            
            # Insert food booking (multiple times based on quantity)
            for _ in range(quantity):
                conn.execute(
                    """
                    INSERT INTO FOOD_BOOKING (CUSTOMER_ID, FOOD_ID, NO_OF_DAYS, FOOD_PAYMENT)
                    VALUES (?, ?, ?, ?)
                    """,
                    (customer_id, food_id, no_of_days, food_payment / quantity if food_payment else 0),
                )
            
            conn.commit()
            
            return {
                "success": True,
                "customer_id": customer_id,
                "food_id": food_id,
                "quantity": quantity,
                "no_of_days": no_of_days,
                "food_payment": food_payment,
                "message": f"Food booking created successfully"
            }
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/rooms/available")
def get_available_rooms() -> List[Dict[str, Any]]:
    try:
        with get_conn() as conn:
            cur = conn.execute(
                """
                SELECT ROOM_ID, PRICE, TYPE, STATUS
                FROM ROOM_NOS
                WHERE STATUS = 'Available'
                ORDER BY ROOM_ID
                """
            )
            return [dict(row) for row in cur.fetchall()]
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/room-bookings")
def create_room_booking(booking: RoomBookingRequest) -> Dict[str, Any]:
    try:
        with get_conn() as conn:
            # Verify customer exists
            cur = conn.execute("SELECT CUSTOMER_ID FROM USER WHERE CUSTOMER_ID = ?", (booking.customer_id,))
            if cur.fetchone() is None:
                raise HTTPException(status_code=404, detail=f"Customer {booking.customer_id} not found")
            
            # Verify room exists
            cur = conn.execute("SELECT ROOM_ID, STATUS FROM ROOM_NOS WHERE ROOM_ID = ?", (booking.room_id,))
            room = cur.fetchone()
            if room is None:
                raise HTTPException(status_code=404, detail=f"Room {booking.room_id} not found")
            
            # Insert booking
            cur = conn.execute(
                """
                INSERT INTO ROOM_BOOKING (CUSTOMER_ID, ROOM_ID, ENTRY_DATE, EXIT_DATE, ENTRY_TIME, EXIT_TIME)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (booking.customer_id, booking.room_id, booking.entry_date, booking.exit_date, 
                 booking.entry_time, booking.exit_time),
            )
            booking_id = cur.lastrowid
            
            # Update room status to Occupied
            conn.execute("UPDATE ROOM_NOS SET STATUS = 'Occupied' WHERE ROOM_ID = ?", (booking.room_id,))
            conn.commit()
            
            return {
                "booking_id": booking_id,
                "customer_id": booking.customer_id,
                "room_id": booking.room_id,
                "entry_date": booking.entry_date,
                "exit_date": booking.exit_date,
                "entry_time": booking.entry_time,
                "exit_time": booking.exit_time,
                "message": "Room booking created successfully"
            }
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))


def generate_customer_id(name: str, conn: sqlite3.Connection) -> str:
    """Generate custom customer ID: CS_DDMMYY_FirstThreeLetters_TimePreference"""
    # Get current date in DDMMYY format
    now = datetime.now()
    date_str = now.strftime("%d%m%y")
    
    # Get first 3 letters of name (uppercase)
    name_prefix = name.strip()[:3].upper()
    
    # Get time preference (count of bookings today + 1)
    today = now.strftime("%Y-%m-%d")
    cur = conn.execute(
        "SELECT COUNT(*) FROM USER WHERE DATE_OF_BOOKING = ?",
        (today,)
    )
    count = cur.fetchone()[0]
    time_pref = count + 1
    
    # Format: CS_DDMMYY_XXX_N
    customer_id = f"CS_{date_str}_{name_prefix}_{time_pref}"
    return customer_id


@app.post("/customer-booking")
def create_customer_booking(data: Dict[str, Any]) -> Dict[str, Any]:
    """Complete customer booking flow: create customer, address, and room bookings"""
    try:
        with get_conn() as conn:
            customer_data = data.get("customer", {})
            booking_data = data.get("booking", {})
            payment_data = data.get("payment", {})
            
            # Generate custom customer ID
            customer_name = customer_data.get("name", "")
            custom_customer_id = generate_customer_id(customer_name, conn)
            
            # Insert address proof
            cur = conn.execute(
                """
                INSERT INTO ADDRESS_PROOF (LINE_1, LINE_2, NATIONALITY, AADHAR, PASSPORT)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    customer_data.get("addressLine1"),
                    customer_data.get("addressLine2"),
                    customer_data.get("nationality"),
                    customer_data.get("idProofNumber") if customer_data.get("idProofType") == "aadhar" else None,
                    customer_data.get("idProofNumber") if customer_data.get("idProofType") == "passport" else None,
                ),
            )
            address_id = cur.lastrowid
            
            # Insert customer with custom ID
            # Split name into first and last
            full_name = customer_data.get("name", "")
            name_parts = full_name.strip().split(maxsplit=1)
            first_name = name_parts[0] if len(name_parts) > 0 else ""
            last_name = name_parts[1] if len(name_parts) > 1 else ""
            
            cur = conn.execute(
                """
                INSERT INTO USER (CUSTOMER_ID, FIRST_NAME, LAST_NAME, DATE_OF_BIRTH, EMAIL_ID, PHONE_NO_1, PHONE_NO_2, 
                                 STATUS, NO_OF_MEMBERS, DATE_OF_BOOKING, ROOM_PAYMENT, ENTRY_DATE, EXIT_DATE, ADDRESS_ID)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, DATE('now'), ?, ?, ?, ?)
                """,
                (
                    custom_customer_id,
                    first_name,
                    last_name,
                    customer_data.get("dob"),
                    customer_data.get("email"),
                    customer_data.get("phone1"),
                    customer_data.get("phone2"),
                    "Registered",
                    int(customer_data.get("noOfMembers", 1)),
                    payment_data.get("amount", 0),  # ROOM_PAYMENT
                    booking_data.get("checkIn"),
                    booking_data.get("checkOut"),
                    address_id,
                ),
            )
            customer_id = custom_customer_id
            
            # Insert room bookings for each room type
            booking_ids = []
            rooms = booking_data.get("rooms", {})
            for room_type, count in rooms.items():
                if count > 0:
                    # Find available rooms of this type
                    room_cur = conn.execute(
                        "SELECT ROOM_ID FROM ROOM_NOS WHERE TYPE = ? AND STATUS = 'Available' LIMIT ?",
                        (room_type, count),
                    )
                    available_rooms = room_cur.fetchall()
                    
                    for room_row in available_rooms:
                        room_id = room_row[0]
                        cur = conn.execute(
                            """
                            INSERT INTO ROOM_BOOKING (CUSTOMER_ID, ROOM_ID, ENTRY_DATE, EXIT_DATE)
                            VALUES (?, ?, ?, ?)
                            """,
                            (customer_id, room_id, booking_data.get("checkIn"), booking_data.get("checkOut")),
                        )
                        booking_ids.append(cur.lastrowid)
                        
                        # Update room status
                        conn.execute("UPDATE ROOM_NOS SET STATUS = 'Occupied' WHERE ROOM_ID = ?", (room_id,))
            
            # Insert transaction
            payment_method = payment_data.get("method", "credit")
            conn.execute(
                """
                INSERT INTO TRANSACTIONS (CUSTOMER_ID, CREDIT, DEBIT, UPI, CASH)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    customer_id,
                    payment_data.get("amount") if payment_method in ["credit", "debit"] else 0,
                    0,
                    payment_data.get("gpayId") if payment_method == "gpay" else None,
                    0,
                ),
            )
            
            conn.commit()
            
            return {
                "success": True,
                "customer_id": customer_id,
                "booking_id": booking_ids[0] if booking_ids else None,
                "booking_ids": booking_ids,
                "message": "Booking created successfully"
            }
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))
