import sqlite3
import random

# Connect to database (created in same folder)
conn = sqlite3.connect("online_retail.db")
cursor = conn.cursor()

# Enable foreign key enforcement
cursor.execute("PRAGMA foreign_keys = ON;")

# Generate Customers

cities = ["London", "Manchester", "Birmingham", "Leeds", "Liverpool"]
levels = ["Bronze", "Silver", "Gold"]

for i in range(200):  # 200 customers
    cursor.execute(
        "INSERT INTO customers (Age, gender, city, MembershipLevel, Joinyear) VALUES (?, ?, ?, ?, ?)",
        (
            random.randint(18, 70),
            random.choice(["Male", "Female"]),
            random.choice(cities),
            random.choice(levels),
            random.randint(2018, 2024)
        )
    )

# Generate Products

categories = ["Electronics", "Clothing", "Food", "Books"]

for i in range(150):  # 150 products
    cursor.execute(
        "INSERT INTO products (ProductName, Category, Price) VALUES (?, ?, ?)",
        (
            "Product" + str(i),
            random.choice(categories),
            round(random.uniform(5, 200), 2)
        )
    )


# Generate Orders

for i in range(1200):  # 1200 orders (1000+ requirement satisfied)
    cursor.execute(
        "INSERT INTO orders (CustomerID, OrderYear, OrderHour, PaymentMethod) VALUES (?, ?, ?, ?)",
        (
            random.randint(1, 200),
            random.randint(2021, 2024),
            random.randint(0, 23),
            random.choice(["Card", "Cash", "Online"])
        )
    )

# Generate OrderItems

for i in range(3000):  # 3000 order items
    try:
        cursor.execute(
            "INSERT INTO Orderitems (OrderID, ProductID, Quantity, itemPrice) VALUES (?, ?, ?, ?)",
            (
                random.randint(1, 1200),
                random.randint(1, 150),
                random.randint(1, 5),
                round(random.uniform(5, 200), 2)
            )
        )
    except sqlite3.IntegrityError:
        # Ignore duplicate composite key errors
        pass

conn.commit()
conn.close()

print("Database filled successfully")
