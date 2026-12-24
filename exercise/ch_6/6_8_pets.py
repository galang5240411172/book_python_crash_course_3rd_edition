pet_0 ={
    'kind':'snake',
    'owner':'james'
}

pet_1 ={
    'kind':'dog',
    'owner':'pat'
}

pet_2 ={
    'kind':'cat',
    'owner':'jessica'
}

pets =[pet_0, pet_1, pet_2]

for pet in pets:
    for k, v in pet.items():
        print(f"{k}: {v}")
    print()