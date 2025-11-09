menu ={
    "pizza":15,
    "hamburger":5,
    "chicken":8,
    "shawarma":7,
    "fries":1.5
}
print("********menu********")
for dish_name in menu :
    print(dish_name,":", menu[dish_name],"$")
print("*******************")
num= int(input("Enter the number of dishes:"))
order=[]
# print(menu)
# for key in menu:
#   print(key,":",menu[key])
for count in range(num) :
  dish={}
  dish["name"]=input("choose a dish from the menu :")
  dish["qty"]=int(input("Enterthe quantity : "))
  order.append(dish)
  print(order)
print("--------------")
print("you has chosen :")
total = 0
for dish in order :
#    print(dish["name"],":",dish["qty"], "slary",slary)
   slary = dish["qty"]*menu[dish["name"]]
   print(dish["name"],":",dish["qty"], "slary", ":",slary)
   total =total + slary
   print(f"Total: {total} $")
   