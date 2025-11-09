# T =(1,2,4)#unless
# D ={x:x**2 for x in range (3)}
# print(D)

# def outer_fun():
#     num = 5
#     def inner_fun():
#         num = 2
#         num +=2

#     inner_fun()
#     print(num)
# outer_fun()

# num = int(input("Enter the number :"))
# if num % 2 == 1:
#     print(f"{num} is  a prime number")
# else:
#     print(f"{num} is not a prime number")

# data =[('USA',21),('IND',91)]
# for i,_ in data:
#     print(i,end=' ')
# def test_exception():
#     try:
#         print("hello world")
#         return
#     finally:
#         print("python.joy")
# test_exception()
# def logical(x):
#     if x==1:
#         return 1
#     else:
#         return (x+logical(x-1))
# result = logical(3)
# print(result)

# I = list("1234")
# I[0] = I[1] = 5
# print(I)
# num = 5
# def py_func():
#     global num
#     num =10
# print(num)
# py_func()
# print(num)

# i = 1
# while True:
#     if i % 3==0:
#         break
#     print(i)
#     i += 1

# my_list = {1,2,3,4,5,6,7,8,9,10}
# reslut = list(filter(lambda x : x % 2 ==0, my_list))
# print(reslut)

# class Product:
#     pass
# prods =[]

# for i in range(1,4):
#     obj = Product()
#     obj.price = i * 6
#     prods.append(obj)

# for prod in prods :
#     if prod.price > 10:
#         print(prod.price)


# a=0.2+0.4
# b=0.6
# print(a==b)
# a= 0.1+0.3
# b=0.4
# print(a == b)
list1=[1,2,3]
list2=list1
list2.append(4)
print(list1)
print(list2)
print(list2.__dir__)
print(list1.__dir__)
