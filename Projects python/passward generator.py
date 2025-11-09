#collect user prefernces
# - length
# - should contain uppercase
# - should contain special character
# - should contain digits
#get all available characters
#randomly pick characters up to the length
#ensure we have at least one of each character type
#ensure length is valid

import random
import string
import secrets

# letters= string.ascii_letters

# def generator_passward():
#     length=int(input("Enter the desired password length:").strip())
#     include_uppercase=input("Include uppercase letters?(Yes/no):").strip().lower()
#     include_special=input("Include special letters?(Yes/no):").strip().lower()
#     include_digits=input("Include digits number?(Yes/no):").strip().lower()
#     if length<4:
#         print("the length less than")
#         return

#     lower=string.ascii_lowercase
#     uppercase=string.ascii_uppercase if include_uppercase=="yes" else ""
#     special=string.punctuation if include_special=="yes" else ""
#     digits=string.digits if include_digits=="yes" else ""
#     all_character= lower + uppercase + special + digits
#     requierd_character=[]
#     if include_uppercase=="yes":
#         requierd_character.append(random.choice(uppercase))
#     if include_special=="yes":
#         requierd_character.append(random.choice(special))
#     if include_digits=="yes":
#         requierd_character.append(random.choice(digits))
#     remain_length= length - len(requierd_character)
#     password=requierd_character
#     for _ in range(remain_length):
#         character= random.choice(all_character)
#         password.append(character)
#     random.shuffle(password)
#     str_pasword="".join(password)
#     return str_pasword

# password= generator_passward()
# print(password)
def create_pw(length_pw=12):
    letters=string.ascii_letters
    special=string.punctuation
    digits=string.digits
    all_characters=letters + special + digits
    pwd =""
    strong_pwd=False
    while not strong_pwd:
        pwd=""
        for _ in range(length_pw):
            pwd=''.join(secrets.choice(all_characters))
        if (any(char in digits for char in pwd)and sum(char in special for char in pwd)>=2):
            strong_pwd=True
    return pwd
if __name__ =='__main__':
    print(create_pw(12))
