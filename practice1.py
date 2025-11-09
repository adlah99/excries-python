# s1="learn all about"
# s2="python strings"
# s2.title()
# s3=s1+s2
# print(len(s3))
# s3.find("Python")    
# print("hello")      
# num1=float(input("enter num1:"))
# num2=float(input("enter num2:"))
# num3=float(input("enter num3:"))
# aveg = (num1+num2+num3)/3
# print("the averge:",aveg) 

#if statement 
# temp = float(input("Enter a temperature:"))
# if temp < 20 :
#     print("it's cold ")
    
# print("done")    

# number= int(input("Enter intger number:"))
# if number%2==0:
#     print("the number is even")
# else:
#     print("the number is odd")
    # message = "Even"
# else:
#     message = "Odd"
# message = "Even" if number % 2 == 0 else "Odd"
# print(message)

# برنامج لادخال درجة الحرارة 
# temp = float(input("Enter a temperature:"))
# if temp < 20 :
#     print("IT's cold")
# elif temp <= 33 :
#     print(" It's nice")
#     print("Go for a walk outside")
# else:
#     print("It's warm")
#     print("drink water")
# print("done")
#  برنامج لانشاء الة حاسبة بسيطة
# num1 = float(input(" Enter the frist number :"))
# num2 = float(input(" Enter the second number :"))
# op = input(" Enter the operator(+,/,-,*):")
# if op == '+' :
#   print( result = num1 + num2)
# elif op == '/' :
#   if num2 != 0 :
#     print(result = num1 / num2)
#   else:
#     print("can't divid by  zero")
# elif op == '%' :
#   print( result = num1 % num2)
# else:
#   print("unknown operator")

# match op :
#     case '+' :
#         print(num1 + num2)
#     case '-' :
#         print(num1-num2)
#     case '*' :
#         print(num1*num2)
#     case '/' :
#         if num2 != 0 :
#             print(num1/num2)

#         else:
#             print(" can not divided by zero")
#     case _ :
#         print("unknown operator")
#القواميس قي باسشون
# contacts= {
#         "zied" :50200201,
#         "nour" : 22100305,
#         "omar" : 95450500,
#         "bilel" : 55700107


#         }
# print(contacts["nour"])
# print(contacts.get['ali','name not found'])
# contacts.update( {'zied': 50378902} )
# print(contacts)
# a={2,5,6,7}
# b={4,8,9,1}

# print(a+b)
# my_list = [1,2,3,4,5]
# reslut = reduce(lambda x,y : x*y , my_list)
# reslut = list(filter)
# num = 456723
# c=list(num)
# # print(c)
# x= str(c)
# print(x)
# x= str(num)
# for i in x:

#     z=max(x)
# def descending_order(num):
#     # Bust a move right here
    
        
    
# return numb + descending_order(out)
# print(descending_order(8570342))
# def descending_order(num):
    
#     x = str(num)
#     while num != "":
#         # x=str(num)
#         numb=max(x)
#         out=x.replace(numb,"")
#         output= numb + max(out)
#     return output



# print(descending_order(8479942))
# num=859325
# x=str(num)
# r=max(x)
# out=x.replace(r,'')
# number = r + max(out)
# print(out)
# def Descending_Order(num):
#     return int(''.join(sorted(str(num))[::-1]))
# print(Descending_Order(8479942))

# def descending_order(num):
#     # Bust a move right here
#     x = str(num)
#     while x != "":

#         # x=str(num)
#         numb=max(x)
#         x =x.replace(numb,"")
#         output= numb + max(x)
#     int(output)
#     return output



# print(descending_order(8479942))
# num = 88904995
# # print(sorted(str(num),reverse=True))
# x = str(num)
   
# while x != "":

#         # x=str(num)
#     numb=max(x)
#     x =x.replace(numb,"")
#     output= numb 
#     print(output)
# def unique_in_order(sequence):
#     elements=[]
#     for seq in str(sequence):
        
#         if seq not in elements:
#             elements += seq
            
#     return elements
# print(unique_in_order((1,7,9,9,1,8,8)))
# num =(1,78,2,985)
# y=str(num)
# s="".join(y)
# print(s)
# def is_unique(sequence):
        
#     element=[]
#     simple=list(sequence)
#     i=len(simple)
#     for j,seq in enumerate(simple), j<i:
#         if seq == simple[j+1]:
#             # letter = []
#             # if seq  not in letter:
#             #     letter.append(seq)
#             #     element.extend(letter)
#             pass
#         else:
#             element.append(seq)
             
         


        

            # if seq not in element:
            # if sequence[0] == sequence[1]:
                 
            # element.append(seq)
    # if simple[0]==simple[1]:
    #     seq= simple[0]=simple[1]     
    #     letter = []
    #     if seq  not in letter:
    #         letter.append(seq)
    #         element.extend(letter)
            

                  
#     return element
# x=is_unique('aaadddeeeaaa')
# print(x)
# def square_digits(num):
#     # Your code here
#     number =''
#     for x in str(num):
#         y=int(x)**2
#         a=str(y)
#         number+=a
#     return int(number)
# print(square_digits(985))     
# def is_isogram(string):
#     #your code here
#     arrg=[]
#     for x in string.lower():
#         if x not in arrg:
#             arrg.append(x)
#             if string.lower().index(x) == len(string)-1:
#                 print('True')



#             # return True
#         elif x in arrg:
#             print('false')
#             break
        
        
# print(is_isogram('aba')) 
# def is_isogram(string):
#     #your code here
#     string.lower()
#     for x in string:
#         string.replace(x,'')
#         if x not in string:
#             continue
#         elif x in string:
#             print('false')
#             break
#         elif x == '':
#             print('true')
# is_isogram("Dermatoglyphics")

def xo(s):
    if s.lower().count('o') == s.lower().count('x'):
        return True
    else :
        return False

