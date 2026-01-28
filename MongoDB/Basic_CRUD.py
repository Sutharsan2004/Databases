#!pip install pymongo[srv] 
from pymongo import MongoClient

# connection string
MONGO_URI = "mongodb+srv://<your-user-name>:<your-password>@mycluster.9fcv7pk.mongodb.net/"

client = MongoClient(MONGO_URI)

db = client['MyDb']
print(db)
MyCollection = db["MyTable"]

while True:
    print("\nChoose an operation:")
    print("Insert | Find | Update | Delete | Exit")
    opt = input("Enter option: ").lower()

    if opt == "insert":
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        domain = input("Enter domain: ")

        data = {
            "Name": name,
            "Age": age,
            "Domain": domain
        }

        MyCollection.insert_one(data)
        print("Record inserted successfully")

    elif opt == "find":
        print("Find Single or Multiple?")
        f_opt = input("Enter single/multiple: ").lower()

        if f_opt == "single":
            name = input("Enter name: ")
            res = MyCollection.find_one({"Name": name})
            print(res)

        elif f_opt == "multiple":
            names = input("Enter names (comma separated): ")
            name_list = [n.strip() for n in names.split(",")]

            res = MyCollection.find({"Name": {"$in": name_list}})
            for doc in res:
                print(doc)

    elif opt == "update":
        print("Update Single or Multiple?")
        u_opt = input("Enter single/multiple: ").lower()

        field = input("Which field to update (Name/Age/Domain): ")
        new_value = input("Enter new value: ")

        if field.lower() == "age":
            new_value = int(new_value)

        if u_opt == "single":
            name = input("Enter name to update: ")

            MyCollection.update_one(
                {"Name": name},
                {"$set": {field: new_value}}
            )
            print("Record updated")

        elif u_opt == "multiple":
            names = input("Enter names (comma separated): ")
            name_list = [n.strip() for n in names.split(",")]

            MyCollection.update_many(
                {"Name": {"$in": name_list}},
                {"$set": {field: new_value}}
            )
            print("Multiple records updated")

    elif opt == "delete":
        print("Delete Single or Multiple?")
        d_opt = input("Enter single/multiple: ").lower()

        if d_opt == "single":
            name = input("Enter name to delete: ")
            MyCollection.delete_one({"Name": name})
            print("Record deleted")

        elif d_opt == "multiple":
            names = input("Enter names (comma separated): ")
            name_list = [n.strip() for n in names.split(",")]

            MyCollection.delete_many({"Name": {"$in": name_list}})
            print("🗑️ Multiple records deleted")

    elif opt == "exit":
        print("Exiting program")
        break

    else:
        print("Invalid option, try again")
