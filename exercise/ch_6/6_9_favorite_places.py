favorite_places = {
    'sugeng' : ['jakarta', 'bali'],
    'sukamto' : ['semarang'],
    'supartyah' : ['jakarta, cilegon']
}

for name, places in favorite_places.items():
    print(f"Favorite place for {name} is:")
    for place in places:
        print(f"\t{place}")
    
