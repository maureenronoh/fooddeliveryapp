from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from typing import List, Optional
import uuid
from datetime import datetime
import jwt
import hashlib

app = FastAPI(title="Food Delivery API", version="1.0.0")
security = HTTPBearer()
SECRET_KEY = "your-secret-key-here"

# CORS middleware for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Data models
class User(BaseModel):
    id: str
    email: str
    name: str
    phone: Optional[str] = None

class UserLogin(BaseModel):
    email: str
    password: str

class UserRegister(BaseModel):
    email: str
    password: str
    name: str
    phone: Optional[str] = None
class MenuItem(BaseModel):
    id: str
    name: str
    description: str
    price: float
    category: str
    image_url: Optional[str] = None

class Restaurant(BaseModel):
    id: str
    name: str
    description: str
    cuisine_type: str
    rating: float
    delivery_time: str
    image_url: Optional[str] = None
    menu: List[MenuItem] = []

class OrderItem(BaseModel):
    menu_item_id: str
    quantity: int
    name: str
    price: float

class Order(BaseModel):
    id: str
    restaurant_id: str
    items: List[OrderItem]
    total: float
    status: str
    created_at: datetime

# In-memory data storage
restaurants_db = []
orders_db = []
users_db = []

# Sample users
users_db.append({
    "id": "1",
    "email": "demo@example.com",
    "password": hashlib.sha256("password123".encode()).hexdigest(),
    "name": "Demo User",
    "phone": "+1234567890"
})

# Expanded sample data with more restaurants and menu items
sample_restaurants = [
    Restaurant(
        id="1",
        name="Pizza Palace",
        description="Authentic Italian pizzas made with fresh ingredients",
        cuisine_type="Italian",
        rating=4.5,
        delivery_time="30-45 min",
        image_url="https://images.unsplash.com/photo-1513104890138-7c749659a591?w=400",
        menu=[
            MenuItem(id="1", name="Margherita Pizza", description="Classic tomato sauce, fresh mozzarella, and basil", price=12.99, category="Pizza", image_url="https://images.unsplash.com/photo-1604382354936-07c5d9983bd3?w=300"),
            MenuItem(id="2", name="Pepperoni Pizza", description="Pepperoni with mozzarella cheese and tomato sauce", price=15.99, category="Pizza", image_url="https://images.unsplash.com/photo-1628840042765-356cda07504e?w=300"),
            MenuItem(id="3", name="Quattro Stagioni", description="Four seasons pizza with ham, mushrooms, artichokes, and olives", price=18.99, category="Pizza", image_url="https://images.unsplash.com/photo-1565299624946-b28f40a0ca4b?w=300"),
            MenuItem(id="4", name="Caesar Salad", description="Fresh romaine lettuce with parmesan and croutons", price=8.99, category="Salad", image_url="https://images.unsplash.com/photo-1546793665-c74683f339c1?w=300"),
            MenuItem(id="5", name="Garlic Bread", description="Crispy bread with garlic butter and herbs", price=5.99, category="Appetizer", image_url="https://images.unsplash.com/photo-1573140247632-f8fd74997d5c?w=300"),
        ]
    ),
    Restaurant(
        id="2",
        name="Burger Barn",
        description="Gourmet burgers and crispy fries made to perfection",
        cuisine_type="American",
        rating=4.2,
        delivery_time="25-35 min",
        image_url="https://images.unsplash.com/photo-1571091718767-18b5b1457add?w=400",
        menu=[
            MenuItem(id="6", name="Classic Burger", description="Beef patty with lettuce, tomato, and special sauce", price=9.99, category="Burger", image_url="https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=300"),
            MenuItem(id="7", name="Bacon Cheeseburger", description="Beef patty with bacon, cheese, and all the fixings", price=12.99, category="Burger", image_url="https://images.unsplash.com/photo-1553979459-d2229ba7433a?w=300"),
            MenuItem(id="8", name="Veggie Burger", description="Plant-based patty with avocado and sprouts", price=10.99, category="Burger", image_url="https://images.unsplash.com/photo-1525059696034-4967a729002e?w=300"),
            MenuItem(id="9", name="Cheese Fries", description="Crispy fries with melted cheese sauce", price=6.99, category="Sides", image_url="https://images.unsplash.com/photo-1573080496219-bb080dd4f877?w=300"),
            MenuItem(id="10", name="Onion Rings", description="Golden crispy onion rings with ranch dip", price=5.99, category="Sides", image_url="https://images.unsplash.com/photo-1639024471283-03518883512d?w=300"),
        ]
    ),
    Restaurant(
        id="3",
        name="Sushi Zen",
        description="Fresh sushi and Japanese cuisine crafted by expert chefs",
        cuisine_type="Japanese",
        rating=4.7,
        delivery_time="40-55 min",
        image_url="https://images.unsplash.com/photo-1579584425555-c3ce17fd4351?w=400",
        menu=[
            MenuItem(id="11", name="California Roll", description="Crab, avocado, and cucumber with sesame seeds", price=8.99, category="Sushi", image_url="https://images.unsplash.com/photo-1553621042-f6e147245754?w=300"),
            MenuItem(id="12", name="Salmon Nigiri", description="Fresh salmon over seasoned sushi rice", price=12.99, category="Sushi", image_url="https://images.unsplash.com/photo-1579584425555-c3ce17fd4351?w=300"),
            MenuItem(id="13", name="Dragon Roll", description="Eel and cucumber topped with avocado", price=15.99, category="Sushi", image_url="https://images.unsplash.com/photo-1617196034796-73dfa7b1fd56?w=300"),
            MenuItem(id="14", name="Miso Soup", description="Traditional soybean paste soup with tofu", price=4.99, category="Soup", image_url="https://images.unsplash.com/photo-1606491956689-2ea866880c84?w=300"),
            MenuItem(id="15", name="Chicken Teriyaki", description="Grilled chicken with teriyaki sauce and rice", price=13.99, category="Main", image_url="https://images.unsplash.com/photo-1546833999-b9f581a1996d?w=300"),
        ]
    ),
    Restaurant(
        id="4",
        name="Taco Fiesta",
        description="Authentic Mexican flavors with fresh ingredients",
        cuisine_type="Mexican",
        rating=4.3,
        delivery_time="20-30 min",
        image_url="https://images.unsplash.com/photo-1565299585323-38174c4a6471?w=400",
        menu=[
            MenuItem(id="16", name="Beef Tacos", description="Seasoned ground beef with lettuce, cheese, and salsa", price=7.99, category="Tacos", image_url="https://images.unsplash.com/photo-1565299585323-38174c4a6471?w=300"),
            MenuItem(id="17", name="Chicken Quesadilla", description="Grilled chicken and cheese in a crispy tortilla", price=9.99, category="Quesadilla", image_url="https://images.unsplash.com/photo-1618040996337-56904b7850b9?w=300"),
            MenuItem(id="18", name="Guacamole & Chips", description="Fresh avocado dip with crispy tortilla chips", price=6.99, category="Appetizer", image_url="https://images.unsplash.com/photo-1541544181051-e46607bc22a4?w=300"),
            MenuItem(id="19", name="Burrito Bowl", description="Rice, beans, meat, and fresh toppings", price=11.99, category="Bowl", image_url="https://images.unsplash.com/photo-1626700051175-6818013e1d4f?w=300"),
            MenuItem(id="20", name="Churros", description="Crispy fried pastry with cinnamon sugar", price=4.99, category="Dessert", image_url="https://images.unsplash.com/photo-1541599468348-e96984315921?w=300"),
        ]
    ),
    Restaurant(
        id="5",
        name="Thai Garden",
        description="Aromatic Thai dishes with authentic spices and herbs",
        cuisine_type="Thai",
        rating=4.6,
        delivery_time="35-50 min",
        image_url="https://images.unsplash.com/photo-1559847844-d721426d6edc?w=400",
        menu=[
            MenuItem(id="21", name="Pad Thai", description="Stir-fried noodles with shrimp, tofu, and peanuts", price=12.99, category="Noodles", image_url="https://images.unsplash.com/photo-1559847844-d721426d6edc?w=300"),
            MenuItem(id="22", name="Green Curry", description="Spicy coconut curry with vegetables and basil", price=13.99, category="Curry", image_url="https://images.unsplash.com/photo-1455619452474-d2be8b1e70cd?w=300"),
            MenuItem(id="23", name="Tom Yum Soup", description="Hot and sour soup with shrimp and mushrooms", price=8.99, category="Soup", image_url="https://images.unsplash.com/photo-1569718212165-3a8278d5f624?w=300"),
            MenuItem(id="24", name="Mango Sticky Rice", description="Sweet mango with coconut sticky rice", price=6.99, category="Dessert", image_url="https://images.unsplash.com/photo-1601972599720-ad1b9a5b5c8b?w=300"),
            MenuItem(id="25", name="Spring Rolls", description="Fresh vegetables wrapped in rice paper", price=5.99, category="Appetizer", image_url="https://images.unsplash.com/photo-1594736797933-d0401ba2fe65?w=300"),
        ]
    ),
    Restaurant(
        id="6",
        name="Pasta Corner",
        description="Homemade pasta with traditional Italian recipes",
        cuisine_type="Italian",
        rating=4.4,
        delivery_time="25-40 min",
        image_url="https://images.unsplash.com/photo-1621996346565-e3dbc353d2e5?w=400",
        menu=[
            MenuItem(id="26", name="Spaghetti Carbonara", description="Creamy pasta with bacon and parmesan", price=14.99, category="Pasta", image_url="https://images.unsplash.com/photo-1621996346565-e3dbc353d2e5?w=300"),
            MenuItem(id="27", name="Fettuccine Alfredo", description="Rich and creamy white sauce pasta", price=13.99, category="Pasta", image_url="https://images.unsplash.com/photo-1563379091339-03246963d51a?w=300"),
            MenuItem(id="28", name="Lasagna", description="Layered pasta with meat sauce and cheese", price=16.99, category="Pasta", image_url="https://images.unsplash.com/photo-1574894709920-11b28e7367e3?w=300"),
            MenuItem(id="29", name="Tiramisu", description="Classic Italian coffee-flavored dessert", price=7.99, category="Dessert", image_url="https://images.unsplash.com/photo-1571877227200-a0d98ea607e9?w=300"),
            MenuItem(id="30", name="Bruschetta", description="Toasted bread with tomatoes and basil", price=6.99, category="Appetizer", image_url="https://images.unsplash.com/photo-1572441713132-51c75654db73?w=300"),
        ]
    )
]

restaurants_db.extend(sample_restaurants)

# Authentication functions
def create_token(user_id: str):
    return jwt.encode({"user_id": user_id}, SECRET_KEY, algorithm="HS256")

def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        payload = jwt.decode(credentials.credentials, SECRET_KEY, algorithms=["HS256"])
        return payload["user_id"]
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")

@app.post("/register")
def register(user_data: UserRegister):
    # Check if user already exists
    if any(u["email"] == user_data.email for u in users_db):
        raise HTTPException(status_code=400, detail="Email already registered")
    
    user_id = str(uuid.uuid4())
    hashed_password = hashlib.sha256(user_data.password.encode()).hexdigest()
    
    new_user = {
        "id": user_id,
        "email": user_data.email,
        "password": hashed_password,
        "name": user_data.name,
        "phone": user_data.phone
    }
    users_db.append(new_user)
    
    token = create_token(user_id)
    return {
        "token": token,
        "user": {
            "id": user_id,
            "email": user_data.email,
            "name": user_data.name,
            "phone": user_data.phone
        }
    }

@app.post("/login")
def login(user_data: UserLogin):
    hashed_password = hashlib.sha256(user_data.password.encode()).hexdigest()
    user = next((u for u in users_db if u["email"] == user_data.email and u["password"] == hashed_password), None)
    
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    token = create_token(user["id"])
    return {
        "token": token,
        "user": {
            "id": user["id"],
            "email": user["email"],
            "name": user["name"],
            "phone": user.get("phone")
        }
    }

@app.get("/")
def read_root():
    return {"message": "Food Delivery API"}

@app.get("/restaurants", response_model=List[Restaurant])
def get_restaurants():
    return restaurants_db

@app.get("/restaurants/{restaurant_id}", response_model=Restaurant)
def get_restaurant(restaurant_id: str):
    restaurant = next((r for r in restaurants_db if r.id == restaurant_id), None)
    if not restaurant:
        raise HTTPException(status_code=404, detail="Restaurant not found")
    return restaurant

@app.post("/orders", response_model=Order)
def create_order(order_data: dict):
    order_id = str(uuid.uuid4())
    order = Order(
        id=order_id,
        restaurant_id=order_data["restaurant_id"],
        items=order_data["items"],
        total=order_data["total"],
        status="pending",
        created_at=datetime.now()
    )
    orders_db.append(order)
    return order

@app.get("/orders", response_model=List[Order])
def get_orders():
    return orders_db

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)