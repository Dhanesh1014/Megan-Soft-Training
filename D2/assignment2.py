# Data Types and Their Functions

# 1. Integer (int)

stock = 100
sold = 35

print("Remaining Stock:", stock - sold)
print("Absolute Value:", abs(-35))
print("Maximum Stock:", max(100, 200, 300))
print("Minimum Stock:", min(100, 200, 300))
print("Total Stock:", sum([100, 200, 300]))
print("Power:", pow(2, 3))
print("Bit Length:", stock.bit_length())
print("Division and Remainder:", divmod(100, 30))


# 2. Float (float)

price = 999.99
discount = 10.0

final_price = price - (price * discount / 100)

print("Original Price:", price)
print("Discounted Price:", round(final_price, 2))
print("Is Whole Number:", price.is_integer())
print("Discount Ratio:", discount.as_integer_ratio())
print("Integer Conversion:", int(price))


# 3. Complex (complex)

impedance = 4 + 3j

print("Impedance:", impedance)
print("Real Part:", impedance.real)
print("Imaginary Part:", impedance.imag)
print("Conjugate:", impedance.conjugate())
print("Magnitude:", abs(impedance))


# 4. String (str)
customer = "  dhanesh bandaru  "
email = "DHANESH@GMAIL.COM"
product = "Python Programming Book"

print("Uppercase:", customer.upper())
print("Lowercase Email:", email.lower())
print("Clean Name:", customer.strip())
print("Title Case:", customer.strip().title())
print("Capitalize:", customer.strip().capitalize())

print("Replace:", product.replace("Python", "Java"))
print("Split:", product.split())
print("Find:", product.find("Book"))
print("Count:", product.count("o"))

print("Starts With:", product.startswith("Python"))
print("Ends With:", product.endswith("Book"))

print("Alphabetic:", "Dhanesh".isalpha())
print("Numeric:", "12345".isdigit())
print("Alphanumeric:", "Order123".isalnum())

print("Join:", "-".join(["ORD", "2026", "101"]))
print("Length:", len(product))


# 5. List (list)


cart = ["Laptop", "Mouse", "Keyboard"]

print("Original Cart:", cart)

cart.append("Monitor")
print("Append:", cart)

cart.extend(["USB", "Headphones"])
print("Extend:", cart)

cart.insert(1, "Charger")
print("Insert:", cart)

cart.remove("Mouse")
print("Remove:", cart)

removed = cart.pop()
print("Popped Product:", removed)

print("Index:", cart.index("Laptop"))
print("Count:", cart.count("Laptop"))

cart.sort()
print("Sorted Cart:", cart)

cart.reverse()
print("Reversed Cart:", cart)

backup = cart.copy()
print("Backup:", backup)

cart.clear()
print("Empty Cart:", cart)
print("Backup Cart:", backup)


# 6. Tuple (tuple)
dimensions = (30, 20, 30)

print("Dimensions:", dimensions)
print("Count of 30:", dimensions.count(30))
print("Index of 20:", dimensions.index(20))
print("Number of Dimensions:", len(dimensions))
print("Maximum Dimension:", max(dimensions))
print("Minimum Dimension:", min(dimensions))

length, width, height = dimensions

print("Length:", length)
print("Width:", width)
print("Height:", height)


# 7. Range (range)
order_ids = range(101, 111)

print("Order IDs:", list(order_ids))
print("Start:", order_ids.start)
print("Stop:", order_ids.stop)
print("Step:", order_ids.step)
print("Count:", order_ids.count(105))
print("Index:", order_ids.index(105))
print("Total Orders:", len(order_ids))

# 8. Dictionary (dict)

product = {
    "name": "Laptop",
    "price": 50000,
    "stock": 10
}

print("Product:", product)

print("Product Name:", product.get("name"))
print("Brand:", product.get("brand", "Not provided"))

print("Keys:", product.keys())
print("Values:", product.values())
print("Items:", product.items())

product.update({"price": 48000})
print("Updated Product:", product)

product.setdefault("brand", "Dell")
print("Added Brand:", product)

product.pop("stock")
print("After Pop:", product)

backup = product.copy()

print("Last Item Removed:", product.popitem())

product.clear()

print("Empty Dictionary:", product)
print("Backup:", backup)

fields = dict.fromkeys(["name", "price", "stock"], None)
print("New Product Template:", fields)


# 9. Set (set)

warehouse1 = {"Laptop", "Mouse", "Keyboard"}
warehouse2 = {"Laptop", "Monitor", "Mouse"}

print("Union:", warehouse1.union(warehouse2))

print("Common Products:",
      warehouse1.intersection(warehouse2))

print("Only Warehouse 1:",
      warehouse1.difference(warehouse2))

print("Different Products:",
      warehouse1.symmetric_difference(warehouse2))

warehouse1.add("Charger")
print("After Add:", warehouse1)

warehouse1.update(["USB", "Speaker"])
print("After Update:", warehouse1)

warehouse1.remove("USB")
print("After Remove:", warehouse1)

warehouse1.discard("Tablet")
print("After Discard:", warehouse1)

print("Subset:", {"Laptop"}.issubset(warehouse1))

print("Superset:",
      warehouse1.issuperset({"Laptop", "Mouse"}))

print("Disjoint:",
      warehouse1.isdisjoint(warehouse2))

backup = warehouse1.copy()

warehouse1.clear()

print("Empty Warehouse:", warehouse1)
print("Backup:", backup)


# 10. Boolean (bool)

payment_completed = True
stock_available = True
order_cancelled = False

print("Order Confirmed:",
      payment_completed and stock_available)

print("Order Cancelled:", order_cancelled)

print("Order Active:", not order_cancelled)

print("Stock Status:", bool(10))
print("Empty Cart Status:", bool([]))