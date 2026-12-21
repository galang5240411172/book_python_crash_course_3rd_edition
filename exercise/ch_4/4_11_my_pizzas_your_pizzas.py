fav_pizzas = ["Neapolitan", "New York", "Chicago Deep Dish", "Detroid Style", "Calzone"]

# make a copy of fav_pizzas and called friend_pizzas
friend_pizzas = fav_pizzas[:]

# add a new pizza from original list
fav_pizzas.append('marinara')

# add a new pizza from friend_pizzas
friend_pizzas.append('sicilian')

print("My favorite pizzas are:")
for fav in fav_pizzas:
    print(f"\t{fav}")

print("\nMy Friend's favorite pizzas are:")
for friend in friend_pizzas:
    print(f"\t{friend}")