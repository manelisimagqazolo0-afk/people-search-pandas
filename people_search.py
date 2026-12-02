import pandas as pd

data = pd.read_json("people.json")
while True:
    print("1 = Search, 2 = Add, 3 = Delete, 4 = Show all, 5 = Exit")
    choice = input("What do you want to do? ")

    if choice == "1":
        search = input("Search name or surname: ").strip().lower()
        result = data[
            data["name"].str.lower().str.contains(search) |
            data["surname"].str.lower().str.contains(search)
        ]
        print(result.to_string(index=False) if not result.empty else "⚠️Not found")
    
    elif choice == "2":
        name = input("Name: ")
        surname = input("Surname: ")
        month = int(input("Birth month: "))
        year = int(input("Birth year: "))
        age = 2026 - year
        new_person = pd.DataFrame([{"name": name, "surname": surname, "birth_month": month, "birth_year": year, "age": age}])
        data = pd.concat([data, new_person], ignore_index=True)
        data.to_json("people.json", orient="records", indent=2)
        print("Added! ✅")
        print(data.to_string(index=False))
    
    elif choice == "3":
        search = input("Who to delete? Type name: ").strip().lower()
        data = data[data["name"].str.lower() != search]
        data.to_json("people.json", orient="records", indent=2)   
        print("Deleted! ✅")
        print(data.to_string(index=False))
    
    elif choice == "4":
        print(data.to_string(index=True))
        
    elif choice == "5":
        print("BYE👋👋")
        
    else:
        print("Please enter: 1,2,3,4 or 5")
