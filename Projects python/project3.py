import json
def add():

        name = input("Enter your name:")
        age = input("Your Age:")
        email = input("Your Email:")
        person = {"name":name,"age":age,"email":email}
        return person
def display_people(people):
    for i,person in enumerate(people):
         print( i + 1,"-" , person["name"] ,"|" , person["age"],"|" , person["email"] )

def delete(people):
    display_people(people)
    while True:
        number = input("Enter number person you to delete:")
        try:
            number=int(number)
            if len(people)<number<=0:
                print("Invalid number out of range!")
            else:
                break

        except:
            print("Invalid number")
    people.pop(number-1)
    print(" Successed delete !")
def search(people):
    while True:
        try:
            search_name = input("search for a name:").lower()
            break
        except:
            print("Invalid name !")

    # for i,person in enumerate(people):
    #     for name in person["name"]:
    #         if name == name:
    #             number = i
           
    # print(people[number] )
    reslut=[]
    for person in people:
        name=person["name"]
        if search_name in name:
            reslut.append(person)
    display_people(reslut)

with open("c:/Users/WAFAco/Desktop/vs code/Projects python/contacts.json","r")as f:
    people = json.load(f)["contacts"]


print("Hi Wellcome to the contact Mangement system _^_\n")
while True:
    print()
    print("contact list size", len(people))
    command = input("added or delete or search or 'q' for quite: ").lower()
    if command=='add':
        person=add()
        people.append(person)
        print("person added!")
    elif command=='delete':
        delete(people)

    elif command=='search':
        search(people)
    elif command=='q':
        break

    else:
        print("Invaild command")


with open("c:/Users/WAFAco/Desktop/vs code/Projects python/contacts.json","w")as f:
    json.dump({"contacts":people},f, indent=4)
