cities = ["Portland", "Seatle", "Los Angeles", "San Fransisco", "Chicago"]

# len()

print(f"The number of cities in the list is {len(cities)}")

cities.sort()

print(f"The sorted cities list is: {cities}")

reversed_cities = sorted(cities, reverse=True)

print(f"The reverse sorted cities list is: {reversed_cities}")

cities.reverse()

print(f"The reverse sorted cities list is: {cities}")

print(f"The removed city is: {cities.pop()}")
print(f"The removed city is: {cities.pop()}")
print(f"The removed city is: {cities.pop()}")

print(f"Im currently in {cities[1]}")