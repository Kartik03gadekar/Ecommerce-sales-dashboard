import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

random.seed(42)
np.random.seed(42)

# ── CONFIG ──
N_ORDERS = 5000
START_DATE = datetime(2023, 1, 1)
END_DATE   = datetime(2024, 12, 31)

CATEGORIES = {
    "Electronics":    {"brands": ["Samsung","Apple","Sony","OnePlus","Boat"], "price_range": (500, 80000)},
    "Fashion":        {"brands": ["Zara","H&M","Myntra","FabIndia","Puma"],   "price_range": (299,  8000)},
    "Home & Kitchen": {"brands": ["Prestige","Philips","IFB","Bosch","Pigeon"],"price_range": (199, 25000)},
    "Beauty":         {"brands": ["Lakme","Maybeline","Nykaa","Lotus","WOW"], "price_range": (99,  3500)},
    "Sports":         {"brands": ["Nike","Adidas","Decathlon","Cosco","Yonex"],"price_range": (299, 15000)},
    "Books":          {"brands": ["Penguin","HarperCollins","S.Chand","Arihant","Oxford"],"price_range": (99, 2500)},
}

PRODUCTS = {
    "Electronics":    ["Smartphone","Laptop","Earbuds","Smart Watch","Tablet","Charger","Speaker","Camera"],
    "Fashion":        ["T-Shirt","Jeans","Kurta","Sneakers","Saree","Jacket","Dress","Shorts"],
    "Home & Kitchen": ["Mixer Grinder","Air Fryer","Pressure Cooker","Water Purifier","Toaster","Iron","Fan"],
    "Beauty":         ["Face Wash","Moisturizer","Lipstick","Serum","Sunscreen","Shampoo","Body Lotion"],
    "Sports":         ["Running Shoes","Yoga Mat","Cricket Bat","Badminton Racket","Gym Gloves","Cycle"],
    "Books":          ["Fiction Novel","UPSC Guide","Engineering Textbook","Self Help","Children Story","Cookbook"],
}

CITIES = {
    "Mumbai":    "Maharashtra",  "Delhi":     "Delhi",
    "Bangalore": "Karnataka",    "Hyderabad": "Telangana",
    "Chennai":   "Tamil Nadu",   "Kolkata":   "West Bengal",
    "Pune":      "Maharashtra",  "Ahmedabad": "Gujarat",
    "Jaipur":    "Rajasthan",    "Lucknow":   "Uttar Pradesh",
    "Bhopal":    "Madhya Pradesh","Indore":   "Madhya Pradesh",
    "Surat":     "Gujarat",      "Nagpur":    "Maharashtra",
    "Patna":     "Bihar",
}

PAYMENT_METHODS = ["UPI", "Credit Card", "Debit Card", "Net Banking", "COD", "EMI"]
CHANNELS        = ["Mobile App", "Website", "Mobile App", "Website", "Mobile App"]  # weighted

def random_date(start, end):
    delta = end - start
    # Seasonal boost: higher orders Oct-Dec (festive), lower Jan-Feb
    month_weights = [0.6,0.6,0.8,0.8,0.9,0.9,1.0,1.0,1.1,1.4,1.5,1.3]
    while True:
        d = start + timedelta(days=random.randint(0, delta.days))
        if random.random() < month_weights[d.month - 1] / 1.5:
            return d

rows = []
order_id = 10001

for _ in range(N_ORDERS):
    category = random.choices(
        list(CATEGORIES.keys()),
        weights=[25, 20, 18, 12, 12, 13], k=1
    )[0]
    brand       = random.choice(CATEGORIES[category]["brands"])
    product     = random.choice(PRODUCTS[category])
    price_low, price_high = CATEGORIES[category]["price_range"]
    unit_price  = round(random.uniform(price_low, price_high), 2)
    quantity    = random.choices([1,2,3,4,5], weights=[55,25,12,5,3], k=1)[0]
    discount_pct= random.choices([0,5,10,15,20,25,30], weights=[20,15,20,15,12,10,8], k=1)[0]
    discount_amt= round(unit_price * quantity * discount_pct / 100, 2)
    revenue     = round(unit_price * quantity - discount_amt, 2)
    cost_pct    = random.uniform(0.45, 0.70)
    cost        = round(revenue * cost_pct, 2)
    profit      = round(revenue - cost, 2)

    city        = random.choice(list(CITIES.keys()))
    state       = CITIES[city]
    order_date  = random_date(START_DATE, END_DATE)
    ship_days   = random.choices([1,2,3,4,5,6,7], weights=[5,15,30,25,15,7,3], k=1)[0]
    ship_date   = order_date + timedelta(days=ship_days)
    status      = random.choices(
        ["Delivered","Delivered","Delivered","Returned","Cancelled"],
        weights=[75,75,75,10,15], k=1
    )[0]

    rating      = None
    if status == "Delivered":
        rating = random.choices([1,2,3,4,5], weights=[3,5,15,40,37], k=1)[0]

    rows.append({
        "order_id":       f"ORD-{order_id}",
        "order_date":     order_date.strftime("%Y-%m-%d"),
        "ship_date":      ship_date.strftime("%Y-%m-%d"),
        "category":       category,
        "sub_category":   product,
        "brand":          brand,
        "unit_price":     unit_price,
        "quantity":       quantity,
        "discount_pct":   discount_pct,
        "discount_amt":   discount_amt,
        "revenue":        revenue,
        "cost":           cost,
        "profit":         profit,
        "profit_margin":  round(profit / revenue * 100, 2) if revenue > 0 else 0,
        "city":           city,
        "state":          state,
        "payment_method": random.choice(PAYMENT_METHODS),
        "channel":        random.choice(CHANNELS),
        "order_status":   status,
        "customer_rating": rating,
        "shipping_days":  ship_days,
    })
    order_id += 1

df = pd.DataFrame(rows)
df.to_csv("data/ecommerce_sales.csv", index=False)
print(f"Generated {len(df)} orders")
print(df.dtypes)
print(df.head(3))
