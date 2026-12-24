poll = ['jen', 'mike', 'sarah', 'phil', 'james', 'edward']

favorite_language = {
    'jen':'python',
    'sarah':'c',
    'edward':'rust',
    'phil':'python'
}

for person in poll:
    if person in favorite_language:
        print(f"Thank you {person.capitalize()} for taking the poll")
    else:
        print(f"{person.capitalize()} please take the poll")