import pandas as pd
import random

# Customers
customers = []

cities = ["Delhi", "Noida", "Gurgaon", "Mumbai", "Pune"]

for i in range(1, 51):
    customers.append([
        i,
        f"Customer_{i}",
        random.choice(cities),
         random.randint(18, 50) 
        # randint(18,50) means generate a random age.
    ])
#Now convert the list into a table.
customers_df = pd.DataFrame(
    customers,
    columns=["customer_id", "customer_name", "city", "age"]
)
# now save the table as a csv file.
customers_df.to_csv("data/raw/customers.csv", index=False)
# index=False : prevents pandas from adding an extra numbering column.
print("Customers dataset created!")



# Products

products = [
    [101, "Laptop", "Electronics", 50000],
    [102, "Phone", "Electronics", 25000],
    [103, "Headphones", "Electronics", 3000],
    [104, "Keyboard", "Electronics", 1500],
    [105, "Mouse", "Electronics", 800],
    [106, "Shoes", "Fashion", 2500],
    [107, "T-Shirt", "Fashion", 800],
    [108, "Jeans", "Fashion", 1800],
    [109, "Watch", "Accessories", 3500],
    [110, "Bag", "Accessories", 2200]
]

products_df = pd.DataFrame(
    products,
    columns=["product_id", "product_name", "category", "price"]
)

products_df.to_csv("data/raw/products.csv", index=False)

print("Products dataset created!")


# Orders

orders = []

for order_id in range(1, 201):

    customer_id = random.randint(1, 50)

    product_id = random.randint(101, 110)

    quantity = random.randint(1, 5)

    day = random.randint(1, 28)

    order_date = f"2025-07-{day:02d}"

    orders.append([
        order_id,
        customer_id,
        product_id,
        quantity,
        order_date
    ])

orders_df = pd.DataFrame(
    orders,
    columns=[
        "order_id",
        "customer_id",
        "product_id",
        "quantity",
        "order_date"
    ]
)

orders_df.to_csv("data/raw/orders.csv", index=False)

print("Orders dataset created!")


# Payments

payments = []

payment_methods = [
    "UPI",
    "Credit Card",
    "Debit Card",
    "Net Banking"
]

for payment_id in range(1, 201):

    order_id = payment_id

    amount = random.randint(500, 50000)

    payment_method = random.choice(payment_methods)

    payments.append([
        payment_id,
        order_id,
        amount,
        payment_method
    ])

payments_df = pd.DataFrame(
    payments,
    columns=[
        "payment_id",
        "order_id",
        "amount",
        "payment_method"
    ]
)

payments_df.to_csv("data/raw/payments.csv", index=False)

print("Payments dataset created!")