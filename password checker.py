# real_password = "Admin123"
# attemps = 3
# while attemps>0:
#   password =input("Enter your password :")
#   attemps-=1
#   if real_password ==password:
#     print("corect password")
#     break
# #   else:
# #     password= input("Enter your password :")
# #     attemps-=1
# else:
#   print("////no more attemps//// ") 


"""macth the age from him brithday"""
# from datetime import date
# def get_age (brith_year):
#   today = date.today()
#   age = today.year - brith_year
#   return age


# get_age(1999)


"""macth the average for three number"""

def get_result(num1, num2, num3):
    result = (num1+num2+num3)/3
    if result >= 60:
        # print("Pass")
        return "Pass"
    else:
        # print("Fail")
        return "Fail"

    # return result

 
n1 = float(input("Enter n1:"))
n2 = float(input("Enter n2:"))
n3 = float(input("Enter n3:"))
print("Result :", get_result(n1,n2,n3))