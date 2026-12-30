#Customer service queue

customers = ["Dhanesh", "Prasanna", "Harshitha", "Ravi"]

customer_queue = iter(customers)

print("Serving:", next(customer_queue))
print("Serving:", next(customer_queue))
print("Serving:", next(customer_queue))
print("Serving:", next(customer_queue))

print(next(customer_queue, "No More Customers"))