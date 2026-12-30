# Slicing = Supermarket sales analysis

sales = [
    1200, 1500, 1800, 2000, 2500, 3000, 3500,
    1400, 1600, 1900, 2100, 2600, 3200, 3800
]

print("Total Sales Records:", sales)

# Slicing operations
week1 = sales[:7]
week2 = sales[7:]

print("Week 1 Sales:", week1)
print("Week 2 Sales:", week2)

print("First Three Days:", sales[:3])
print("Last Three Days:", sales[-3:])
print("Alternate Day Sales:", sales[::2])
print("Reverse Sales:", sales[::-1])

# Calculate weekly revenue
print("Week 1 Revenue:", sum(week1))
print("Week 2 Revenue:", sum(week2))

print("Highest Sale:", max(sales))
print("Lowest Sale:", min(sales))

# List methods
sales.append(4000)
sales.extend([4200, 4500])
sales.insert(0, 1000)

print("Updated Sales:", sales)

sales.remove(1000)

removed_sale = sales.pop()
print("Removed Record:", removed_sale)

print("Position of 3000:", sales.index(3000))
print("Occurrences of 1500:", sales.count(1500))

# Backup original records
backup = sales.copy()

sales.sort()
print("Ascending Sales:", sales)

sales.reverse()
print("Descending Sales:", sales)

sales.clear()

print("Cleared Records:", sales)
print("Backup Records:", backup)