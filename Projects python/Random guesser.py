import random

range_top = input("please enter a number :")
if range_top.isdigit():
    range_top = int(range_top)
    if range_top<= 0:

        print("please enter a number greater than 0")
        quit()
else:
    print(" please enter a number ")
    quit()
random_number = random.randint(0,range_top)
guess =0
while True:
  guess+=1
  guesse_number = input("enter  a guess number :")
  
  if guesse_number.isdigit():
      guesse_number= int(guesse_number)
  else:
      print("please enter number next time !")
      continue
  if guesse_number==random_number:
      print("You got it :)*********")
      break
  elif guesse_number>random_number:
      print(" you were above the number !")
      
  elif guesse_number<random_number:
      print(" you were below the number !")
print(f"you have {guess} try")

      
  
      
 
  