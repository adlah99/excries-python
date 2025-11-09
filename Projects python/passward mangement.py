import cryptography
def add():
    name = input("Account Name:")
    password = input("Password:")
    with open("password.txt","a") as f:
        f.write(f"{name}|{password}\n")


def view():
    with open("password.txt","r") as f :
        for line in f .readlines():
            data = line.rstrip()# remove \n
            name , password = data.split("|")
            print(f" name account:{name}, password:{password}\n")

    

while True:
    mode = input("Would you like to add , view or quite :").lower()
    if mode =='q':
        quit()
    elif mode =='add':
        add()
    elif mode =='view':
        view()
    else:
        print("invilad model")
        continue
