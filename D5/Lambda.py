#Cab fare calculation

calculate_fare = lambda distance: 50 + distance * 15

distance = float(input("Enter Distance in KM: "))

print("Distance:", distance)
print("Total Fare:", calculate_fare(distance))