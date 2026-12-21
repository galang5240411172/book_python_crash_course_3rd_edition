# test equality and inequality with strings
string_1 = 'Michael'
string_2 = 'David'

print("Is string_1 = string_2? I predict False")
print(string_1 == string_2)
print("\nIs string_1 != string_2? I Predict True")
print(string_1 != string_2)

# test using lower()
print("\nIs string_1 = string_2.lower()? I Predict False")
print(string_1 == string_2.lower())

# numerical test
number = 10
print("\nIs number = 10? I predict True")
print(number == 10)

print(f"\nIs number != 1? I predict True")
print(number != 1)

print(f"\nIs number > 5? I predict True")
print(number > 5)

print(f"\nIs number < 5? I predict False")
print(number < 5)

print(f"\nIs number <= 11? I predict True")
print(number <= 11)

print(f"\nIs number >= 10? I predict True")
print(number >= 10)

# test keyword and or
print("\nIs number >= 10 AND even? I predict True")
print(number >= 10 and (number % 2 == 0))

print("\nIs number >= 10 AND odd? I predict False")
print(number >= 10 and (number % 2 != 0))

print("\nIs number >= 10 OR odd? I predict True")
print(number >= 10 or (number % 2 != 0))

# test in not
list_1 = ['Michael', 'David']
print("\nIs Paul in list? I predict False")
print('Paul' in list_1)
print("\nIs Michael in list? I predit True")
print('Michael' in list_1)
print("\nIs Michael not in list? I predit False")
print('Michael' not in list_1)