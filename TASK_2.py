serials_db = [ { "title": "Chronicles of the Galaxy", "genre": "Adventure", "seasons": 5, "rating": 8 }, { "title": "Mystery Island", "genre": "Fantasy", "seasons": 3, "rating": 9 }, { "title": "Epic Quest", "genre": "Fantasy", "seasons": 4, "rating": 7 }, { "title": "Crime Files", "genre": "Crime Drama", "seasons": 6, "rating": 7}, { "title": "Medical Miracles", "genre": "Medical Drama", "seasons": 2, "rating": 8 }, { "title": "Time Travelers", "genre": "Adventure", "seasons": 4, "rating": 8 }, { "title": "Comedy Central", "genre": "Comedy", "seasons": 7, "rating": 9 } ]


print("Which action do you wish to chose? : 1. genre / 2. rating / 3. display all")
choice = input("insert the number chosen: ")

if choice =="1":
    genre = input("genre (Capital first letter):")
    for gen in serials_db:
        if gen["genre"] == genre:
            print(gen ["title"])

elif choice == "2":
    rating = int(input("rating: "))
    for show in serials_db:
        if show["rating"] == rating:
            print(show["title"])
        

elif choice == "3":
    for show in serials_db:
        print(show)

else:
    print("Wrong choice. Try again")