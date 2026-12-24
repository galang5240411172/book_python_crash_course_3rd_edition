cities = {
    "Yogyakarta": {
        "country": "Indonesia",
        "population": 376124,
        "fact": "Satu-satunya daerah di Indonesia yang dipimpin oleh seorang Sultan sebagai gubernur."
    },
    "Tokyo": {
        "country": "Jepang",
        "population": 14180000,
        "fact": "Merupakan wilayah metropolitan dengan jumlah penduduk terpadat di dunia."
    },
    "Paris": {
        "country": "Prancis",
        "population": 2102650,
        "fact": "Dikenal sebagai Kota Cahaya karena menjadi salah satu kota pertama di Eropa yang menggunakan penerangan jalan."
    },
    "Kairo": {
        "country": "Mesir",
        "population": 10230000,
        "fact": "Berlokasi tepat di sebelah kompleks Piramida Giza yang merupakan salah satu keajaiban dunia kuno."
    }
}

for city, informations in cities.items():
    print(city)
    for key, value in informations.items():
        print(f"   {key}: {value}")