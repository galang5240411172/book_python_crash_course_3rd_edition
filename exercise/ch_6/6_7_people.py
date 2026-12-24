person_0 ={
    'first_name' : 'sugeng',
    'last_name' : 'triyono',
    'age' : 35,
    'city' : 'temanggung'
}

person_1 ={
    'first_name':'galang',
    'last_name': 'adi pratama',
    'age': 21,
    'city': 'Temanggung'
}

person_2 ={
    'first_name':'helga',
    'last_name': 'raditya',
    'age': 27,
    'city': 'Temanggung'
}

people = [person_0, person_1, person_2]

for person in people:
    for key, value in person.items():
        print(f"{key}: {value}")
    print()