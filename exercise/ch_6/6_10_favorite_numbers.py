favorite_numbers ={
    'sugeng' : [8, 168, 100],
    'sukamto' : [14, 13],
    'supartyah' : [32, 33, 50],
    'darsini' : [24,10,55],
    'sunaryo' : [99]
}

for name, numbers in favorite_numbers.items():
    print(f"\n{name}'s favorite number:")
    for number in numbers:
        print(f" {number}")