# #userInterfaceControl
# from abc import ABC , abstractmethod

# class UICompent(ABC):
#     @abstractmethod
#     def drew(self):#method overriding
#         pass
# class TextBox(UICompent):
#     def drew(self):
#         print("drewing textbox")
# class ListBox(UICompent):
#     def drew(self):
#         print("drewing listbox")
# class CheckBox(UICompent):
#     def drew(self):
#         print("drewing checkbox")
# class PushBox(UICompent):
#     def drew(self):
#         print("drewing pushbox")
# #polymorphism 
# def drew(compents): #duck typing 
#     for compent in compents:
#         compent.drew()
# text_box = TextBox()
# list_box = ListBox()
# check_box = CheckBox()
# push_box = PushBox()
# drew([text_box , list_box , check_box , push_box])

"""RunTime Errors"""
try:
    # distance = float(input("Enter the distance(meters):"))
    # time = float(input("Enter the time(seconds):" ))
    file = open("source.text")
    distance = float(file.readline())
    time = float(file.readline())
    speed = distance/time
    print(f" the speed :{speed:.2f}")
except ZeroDivisionError:
    print("zero can't divded")
except ValueError:
    print("distance and time must be numeric")
else:
    print("no execption")
finally:
    file.close()
print("Execution continues ...")

