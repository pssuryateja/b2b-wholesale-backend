from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import json, os, uuid
from datetime import datetime

app = FastAPI(title="B2B Wholesale API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

ORDERS_FILE = "orders.json"

def load_orders():
    if os.path.exists(ORDERS_FILE):
        with open(ORDERS_FILE) as f:
            return json.load(f)
    return []

def save_orders(orders):
    with open(ORDERS_FILE, "w") as f:
        json.dump(orders, f, indent=2)

PRODUCTS = [
    # ── Grocery ──
    {"id": "g01",  "name": "Maida Flour",        "unit": "10kg Bag",   "price": 420,   "category": "Grocery",   "image": "https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?w=400&q=80"},
    {"id": "g02",  "name": "Sugar",               "unit": "25kg Bag",   "price": 1100,  "category": "Grocery",   "image": "https://images.unsplash.com/photo-1559181567-c3190ca9be3e?w=400&q=80"},
    {"id": "g03",  "name": "Idly Flour",           "unit": "10kg Bag",   "price": 600,   "category": "Grocery",   "image": "https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?w=400&q=80"},
    {"id": "g04",  "name": "Wheat Flour (Atta)",   "unit": "25kg Bag",   "price": 900,   "category": "Grocery",   "image": "https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?w=400&q=80"},
    {"id": "g05",  "name": "Salt",                 "unit": "25kg Bag",   "price": 300,   "category": "Grocery",   "image": "https://images.unsplash.com/photo-1559181567-c3190ca9be3e?w=400&q=80"},
    {"id": "g06",  "name": "Tea Powder",           "unit": "5kg Pack",   "price": 1500,  "category": "Grocery",   "image": "https://images.unsplash.com/photo-1556742049-0cfed4f6a45d?w=400&q=80"},
    {"id": "g07",  "name": "Coffee Powder",        "unit": "5kg Pack",   "price": 2000,  "category": "Grocery",   "image": "https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?w=400&q=80"},
    {"id": "g08",  "name": "Milk Powder",          "unit": "5kg Pack",   "price": 1800,  "category": "Grocery",   "image": "https://images.unsplash.com/photo-1548839140-29a749e1cf4d?w=400&q=80"},
    {"id": "g09",  "name": "Poha",                 "unit": "10kg Bag",   "price": 500,   "category": "Grocery",   "image": "https://images.unsplash.com/photo-1586201375761-83865001e31c?w=400&q=80"},
    {"id": "g10",  "name": "Rava (Semolina)",      "unit": "10kg Bag",   "price": 450,   "category": "Grocery",   "image": "https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?w=400&q=80"},
    {"id": "g11",  "name": "Corn Flour",           "unit": "10kg Bag",   "price": 550,   "category": "Grocery",   "image": "https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?w=400&q=80"},
    {"id": "g12",  "name": "Besan Flour",          "unit": "10kg Bag",   "price": 700,   "category": "Grocery",   "image": "https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?w=400&q=80"},

    # ── Rice ──
    {"id": "r01",  "name": "Basmati Rice",         "unit": "25kg Bag",   "price": 3200,  "category": "Rice",      "image": "https://images.unsplash.com/photo-1536304993881-ff86e0c9d8d5?w=400&q=80"},
    {"id": "r02",  "name": "Sona Masuri Rice",     "unit": "25kg Bag",   "price": 1200,  "category": "Rice",      "image": "https://images.unsplash.com/photo-1586201375761-83865001e31c?w=400&q=80"},
    {"id": "r03",  "name": "HMT Raw Rice",         "unit": "25kg Bag",   "price": 1500,  "category": "Rice",      "image": "https://images.unsplash.com/photo-1586201375761-83865001e31c?w=400&q=80"},
    {"id": "r04",  "name": "Brown Rice",           "unit": "25kg Bag",   "price": 1800,  "category": "Rice",      "image": "https://images.unsplash.com/photo-1586201375761-83865001e31c?w=400&q=80"},
    {"id": "r05",  "name": "Biryani Rice",         "unit": "25kg Bag",   "price": 2200,  "category": "Rice",      "image": "https://images.unsplash.com/photo-1563379091339-03246963d96c?w=400&q=80"},
    {"id": "r06",  "name": "Idli Rice",            "unit": "25kg Bag",   "price": 1100,  "category": "Rice",      "image": "https://images.unsplash.com/photo-1586201375761-83865001e31c?w=400&q=80"},
    {"id": "r07",  "name": "Boiled Rice",          "unit": "25kg Bag",   "price": 1000,  "category": "Rice",      "image": "https://images.unsplash.com/photo-1586201375761-83865001e31c?w=400&q=80"},
    {"id": "r08",  "name": "Premium Kurnool Rice", "unit": "25kg Bag",   "price": 1400,  "category": "Rice",      "image": "https://images.unsplash.com/photo-1586201375761-83865001e31c?w=400&q=80"},
    {"id": "r09",  "name": "Rice (Regular)",       "unit": "25kg Bag",   "price": 700,   "category": "Rice",      "image": "https://images.unsplash.com/photo-1586201375761-83865001e31c?w=400&q=80"},

    # ── Pulses ──
    {"id": "p01",  "name": "Toor Dal",             "unit": "25kg Bag",   "price": 2800,  "category": "Pulses",    "image": "https://images.unsplash.com/photo-1515543237350-b3eea1ec8082?w=400&q=80"},
    {"id": "p02",  "name": "Moong Dal",            "unit": "25kg Bag",   "price": 2600,  "category": "Pulses",    "image": "https://images.unsplash.com/photo-1515543237350-b3eea1ec8082?w=400&q=80"},
    {"id": "p03",  "name": "Urad Dal",             "unit": "25kg Bag",   "price": 2700,  "category": "Pulses",    "image": "https://images.unsplash.com/photo-1515543237350-b3eea1ec8082?w=400&q=80"},
    {"id": "p04",  "name": "Chana Dal",            "unit": "25kg Bag",   "price": 2400,  "category": "Pulses",    "image": "https://images.unsplash.com/photo-1515543237350-b3eea1ec8082?w=400&q=80"},
    {"id": "p05",  "name": "Masoor Dal",           "unit": "25kg Bag",   "price": 2200,  "category": "Pulses",    "image": "https://images.unsplash.com/photo-1515543237350-b3eea1ec8082?w=400&q=80"},
    {"id": "p06",  "name": "Moong Whole",          "unit": "25kg Bag",   "price": 2900,  "category": "Pulses",    "image": "https://images.unsplash.com/photo-1515543237350-b3eea1ec8082?w=400&q=80"},
    {"id": "p07",  "name": "Urad Whole (Gota)",    "unit": "25kg Bag",   "price": 2800,  "category": "Pulses",    "image": "https://images.unsplash.com/photo-1515543237350-b3eea1ec8082?w=400&q=80"},
    {"id": "p08",  "name": "Chana (Whole)",        "unit": "25kg Bag",   "price": 2300,  "category": "Pulses",    "image": "https://images.unsplash.com/photo-1515543237350-b3eea1ec8082?w=400&q=80"},
    {"id": "p09",  "name": "Bengal Gram",          "unit": "25kg Bag",   "price": 2500,  "category": "Pulses",    "image": "https://images.unsplash.com/photo-1515543237350-b3eea1ec8082?w=400&q=80"},
    {"id": "p10",  "name": "Rajma",                "unit": "25kg Bag",   "price": 3200,  "category": "Pulses",    "image": "https://images.unsplash.com/photo-1515543237350-b3eea1ec8082?w=400&q=80"},

    # ── Spices ──
    {"id": "s01",  "name": "Red Chilli Powder",    "unit": "5kg Pack",   "price": 1200,  "category": "Spices",    "image": "https://images.unsplash.com/photo-1526346698789-22fd84314424?w=400&q=80"},
    {"id": "s02",  "name": "Turmeric Powder",      "unit": "5kg Pack",   "price": 900,   "category": "Spices",    "image": "https://images.unsplash.com/photo-1596040033229-a9821ebd058d?w=400&q=80"},
    {"id": "s03",  "name": "Coriander Powder",     "unit": "5kg Pack",   "price": 800,   "category": "Spices",    "image": "https://images.unsplash.com/photo-1596040033229-a9821ebd058d?w=400&q=80"},
    {"id": "s04",  "name": "Cumin (Jeera)",        "unit": "5kg Pack",   "price": 1500,  "category": "Spices",    "image": "https://images.unsplash.com/photo-1596040033229-a9821ebd058d?w=400&q=80"},
    {"id": "s05",  "name": "Mustard Seeds",        "unit": "5kg Pack",   "price": 700,   "category": "Spices",    "image": "https://images.unsplash.com/photo-1596040033229-a9821ebd058d?w=400&q=80"},
    {"id": "s06",  "name": "Garam Masala",         "unit": "5kg Pack",   "price": 2000,  "category": "Spices",    "image": "https://images.unsplash.com/photo-1596040033229-a9821ebd058d?w=400&q=80"},
    {"id": "s07",  "name": "Pepper Powder",        "unit": "5kg Pack",   "price": 2500,  "category": "Spices",    "image": "https://images.unsplash.com/photo-1596040033229-a9821ebd058d?w=400&q=80"},
    {"id": "s08",  "name": "Guntur Chilli",        "unit": "5kg Pack",   "price": 1300,  "category": "Spices",    "image": "https://images.unsplash.com/photo-1526346698789-22fd84314424?w=400&q=80"},
    {"id": "s09",  "name": "Tamarind (Imli)",      "unit": "10kg Box",   "price": 1800,  "category": "Spices",    "image": "https://images.unsplash.com/photo-1596040033229-a9821ebd058d?w=400&q=80"},
    {"id": "s10",  "name": "Dry Mango Powder",     "unit": "5kg Pack",   "price": 1100,  "category": "Spices",    "image": "https://images.unsplash.com/photo-1596040033229-a9821ebd058d?w=400&q=80"},

    # ── Oils ──
    {"id": "o01",  "name": "Cooking Oil",          "unit": "15L Can",    "price": 2100,  "category": "Oils",      "image": "https://images.unsplash.com/photo-1474979266404-7eaacbcd87c5?w=400&q=80"},
    {"id": "o02",  "name": "Rice Bran Oil",        "unit": "15L Can",    "price": 2000,  "category": "Oils",      "image": "https://images.unsplash.com/photo-1474979266404-7eaacbcd87c5?w=400&q=80"},
    {"id": "o03",  "name": "Sunflower Oil",        "unit": "15L Can",    "price": 2100,  "category": "Oils",      "image": "https://images.unsplash.com/photo-1474979266404-7eaacbcd87c5?w=400&q=80"},
    {"id": "o04",  "name": "Mustard Oil",          "unit": "15L Can",    "price": 2200,  "category": "Oils",      "image": "https://images.unsplash.com/photo-1474979266404-7eaacbcd87c5?w=400&q=80"},
    {"id": "o05",  "name": "Groundnut Oil",        "unit": "15L Can",    "price": 2800,  "category": "Oils",      "image": "https://images.unsplash.com/photo-1474979266404-7eaacbcd87c5?w=400&q=80"},
    {"id": "o06",  "name": "Coconut Oil",          "unit": "15L Can",    "price": 3200,  "category": "Oils",      "image": "https://images.unsplash.com/photo-1474979266404-7eaacbcd87c5?w=400&q=80"},

    # ── Vegetables ──
    {"id": "v01",  "name": "Onion",               "unit": "25kg Bag",   "price": 700,   "category": "Vegetables","image": "https://images.unsplash.com/photo-1587049352846-4a222e784d38?w=400&q=80"},
    {"id": "v02",  "name": "Potato",              "unit": "25kg Bag",   "price": 600,   "category": "Vegetables","image": "https://images.unsplash.com/photo-1518977676601-b53f82aba655?w=400&q=80"},
    {"id": "v03",  "name": "Tomato",              "unit": "20kg Box",   "price": 500,   "category": "Vegetables","image": "https://images.unsplash.com/photo-1546470427-0d4a3d6e8e6e?w=400&q=80"},
    {"id": "v04",  "name": "Cabbage",             "unit": "20kg Box",   "price": 400,   "category": "Vegetables","image": "https://images.unsplash.com/photo-1594282486552-05b4d80fbb9f?w=400&q=80"},
    {"id": "v05",  "name": "Carrot",              "unit": "20kg Box",   "price": 800,   "category": "Vegetables","image": "https://images.unsplash.com/photo-1598170845058-32b9d6a5da37?w=400&q=80"},
    {"id": "v06",  "name": "Beans",               "unit": "10kg Box",   "price": 900,   "category": "Vegetables","image": "https://images.unsplash.com/photo-1567375698348-5d9d5ae99de0?w=400&q=80"},
    {"id": "v07",  "name": "Brinjal",             "unit": "15kg Box",   "price": 700,   "category": "Vegetables","image": "https://images.unsplash.com/photo-1594282486552-05b4d80fbb9f?w=400&q=80"},
    {"id": "v08",  "name": "Capsicum",            "unit": "10kg Box",   "price": 1000,  "category": "Vegetables","image": "https://images.unsplash.com/photo-1512552288940-3a300922a275?w=400&q=80"},
    {"id": "v09",  "name": "Green Chilli",        "unit": "5kg Box",    "price": 600,   "category": "Vegetables","image": "https://images.unsplash.com/photo-1526346698789-22fd84314424?w=400&q=80"},
    {"id": "v10",  "name": "Garlic",              "unit": "10kg Box",   "price": 1200,  "category": "Vegetables","image": "https://images.unsplash.com/photo-1540148426945-6cf22a6b2383?w=400&q=80"},
    {"id": "v11",  "name": "Ginger",              "unit": "10kg Box",   "price": 1100,  "category": "Vegetables","image": "https://images.unsplash.com/photo-1593904308061-5a5f7f71c1f4?w=400&q=80"},
    {"id": "v12",  "name": "Spinach",             "unit": "Bundle Box", "price": 300,   "category": "Vegetables","image": "https://images.unsplash.com/photo-1576045057995-568f588f82fb?w=400&q=80"},
    {"id": "v13",  "name": "Cauliflower",         "unit": "15kg Box",   "price": 650,   "category": "Vegetables","image": "https://images.unsplash.com/photo-1459411621453-7b03977f4bfc?w=400&q=80"},

    # ── Dairy ──
    {"id": "d01",  "name": "Paneer",              "unit": "5kg Block",  "price": 1600,  "category": "Dairy",     "image": "https://images.unsplash.com/photo-1631452180519-c014fe946bc7?w=400&q=80"},
    {"id": "d02",  "name": "Butter",              "unit": "5kg Pack",   "price": 2200,  "category": "Dairy",     "image": "https://images.unsplash.com/photo-1589985270826-4b7bb135bc9d?w=400&q=80"},
    {"id": "d03",  "name": "Curd",                "unit": "10kg Pack",  "price": 900,   "category": "Dairy",     "image": "https://images.unsplash.com/photo-1488477181946-6428a0291777?w=400&q=80"},
    {"id": "d04",  "name": "Egg Tray",            "unit": "100 Eggs",   "price": 700,   "category": "Dairy",     "image": "https://images.unsplash.com/photo-1589985270826-4b7bb135bc9d?w=400&q=80"},
    {"id": "d05",  "name": "Fresh Milk",          "unit": "10L Can",    "price": 600,   "category": "Dairy",     "image": "https://images.unsplash.com/photo-1563636619-e9143da7973b?w=400&q=80"},

    # ── Meat ──
    {"id": "m01",  "name": "Chicken",             "unit": "10kg Box",   "price": 2500,  "category": "Meat",      "image": "https://images.unsplash.com/photo-1604503468506-a8da13d11bbd?w=400&q=80"},
    {"id": "m02",  "name": "Mutton",              "unit": "10kg Box",   "price": 7000,  "category": "Meat",      "image": "https://images.unsplash.com/photo-1558030006-450675393462?w=400&q=80"},
    {"id": "m03",  "name": "Fish",                "unit": "10kg Box",   "price": 3000,  "category": "Meat",      "image": "https://images.unsplash.com/photo-1534482421-64566f976cfa?w=400&q=80"},
    {"id": "m04",  "name": "Prawn",               "unit": "5kg Box",    "price": 2500,  "category": "Meat",      "image": "https://images.unsplash.com/photo-1565680018434-b513d5e5fd47?w=400&q=80"},

    # ── Household ──
    {"id": "h01",  "name": "Detergent Powder",    "unit": "10kg Box",   "price": 900,   "category": "Household", "image": "https://images.unsplash.com/photo-1585771724684-38269d6639fd?w=400&q=80"},
    {"id": "h02",  "name": "Dish Wash Liquid",    "unit": "5L Can",     "price": 400,   "category": "Household", "image": "https://images.unsplash.com/photo-1585771724684-38269d6639fd?w=400&q=80"},
    {"id": "h03",  "name": "Floor Cleaner",       "unit": "5L Can",     "price": 500,   "category": "Household", "image": "https://images.unsplash.com/photo-1585771724684-38269d6639fd?w=400&q=80"},
    {"id": "h04",  "name": "Toilet Cleaner",      "unit": "5L Can",     "price": 450,   "category": "Household", "image": "https://images.unsplash.com/photo-1585771724684-38269d6639fd?w=400&q=80"},
    {"id": "h05",  "name": "Hand Wash",           "unit": "5L Can",     "price": 600,   "category": "Household", "image": "https://images.unsplash.com/photo-1585771724684-38269d6639fd?w=400&q=80"},

    # ── Personal Care ──
    {"id": "pc01", "name": "Shampoo",             "unit": "5L Can",     "price": 1200,  "category": "Personal",  "image": "https://images.unsplash.com/photo-1556228578-8c89e6adf883?w=400&q=80"},
    {"id": "pc02", "name": "Soap Box",            "unit": "Box of 72",  "price": 800,   "category": "Personal",  "image": "https://images.unsplash.com/photo-1556228578-8c89e6adf883?w=400&q=80"},
    {"id": "pc03", "name": "Toothpaste Pack",     "unit": "Box of 24",  "price": 700,   "category": "Personal",  "image": "https://images.unsplash.com/photo-1556228578-8c89e6adf883?w=400&q=80"},
]

class OrderItem(BaseModel):
    product_id: str
    product_name: str
    unit: str
    quantity: int
    price: float

class Order(BaseModel):
    business_name: str
    contact_person: str
    phone: str
    address: str
    gst_number: Optional[str] = ""
    items: List[OrderItem]
    subtotal: float
    tax: float
    total_amount: float
    notes: Optional[str] = ""

class OrderStatus(BaseModel):
    status: str

@app.get("/")
def root():
    return {"message": "B2B Wholesale API Running"}

@app.get("/products")
def get_products(category: Optional[str] = None, search: Optional[str] = None):
    products = PRODUCTS
    if category:
        products = [p for p in products if p["category"].lower() == category.lower()]
    if search:
        products = [p for p in products if search.lower() in p["name"].lower()]
    return {"products": products}

@app.get("/products/{product_id}")
def get_product(product_id: str):
    for p in PRODUCTS:
        if p["id"] == product_id:
            return p
    raise HTTPException(status_code=404, detail="Product not found")

@app.get("/categories")
def get_categories():
    cats = list(set(p["category"] for p in PRODUCTS))
    return {"categories": sorted(cats)}

@app.post("/orders")
def create_order(order: Order):
    orders = load_orders()
    new_order = {
        "id": str(uuid.uuid4())[:8].upper(),
        "business_name": order.business_name,
        "contact_person": order.contact_person,
        "phone": order.phone,
        "address": order.address,
        "gst_number": order.gst_number,
        "items": [item.dict() for item in order.items],
        "subtotal": order.subtotal,
        "tax": order.tax,
        "total_amount": order.total_amount,
        "notes": order.notes,
        "status": "pending",
        "created_at": datetime.now().isoformat(),
    }
    orders.append(new_order)
    save_orders(orders)
    return {"success": True, "order_id": new_order["id"]}

@app.get("/orders")
def get_orders(status: Optional[str] = None):
    orders = load_orders()
    if status:
        orders = [o for o in orders if o["status"] == status]
    return {"orders": sorted(orders, key=lambda x: x["created_at"], reverse=True)}

@app.get("/orders/{order_id}")
def get_order(order_id: str):
    orders = load_orders()
    for o in orders:
        if o["id"] == order_id:
            return o
    raise HTTPException(status_code=404, detail="Order not found")

@app.patch("/orders/{order_id}/status")
def update_order_status(order_id: str, update: OrderStatus):
    orders = load_orders()
    for o in orders:
        if o["id"] == order_id:
            o["status"] = update.status
            o["updated_at"] = datetime.now().isoformat()
            save_orders(orders)
            return {"success": True}
    raise HTTPException(status_code=404, detail="Order not found")

@app.delete("/orders/{order_id}")
def delete_order(order_id: str):
    orders = load_orders()
    orders = [o for o in orders if o["id"] != order_id]
    save_orders(orders)
    return {"success": True}
