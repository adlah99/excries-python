# num = int(input("Enter the number :"))
# p = 0
# for i in range(2, num):
#     if num%i ==0:
#         p=1
# if p==1 and num!=2:
#     print(f"the number{num} is not a prime number")
# else:
#     print(f"the number {num} is a prime number")
"""antoher way code"""
number = int(input("Enter a number :"))
if number<2:
    is_prime =False
else:
    is_prime= True
    for i in range(2, int(number ** 0.5)+1):
        if number % i ==0:
            is_prime=False
            break
if is_prime:
    print(number, "is a prime number ")
else:
    print(number,"is not a prime number")
        


