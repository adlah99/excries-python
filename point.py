class Point:

    def __init__(self,x,y):
        self.x=x
        self.y=y

    def __str__(self):
        return f"({self.x},{self.y})"
    
#     def __repr__(self):
#         "تعيد وصف اكثر دقة من str"
#         return  f"Point({self.x},{self.y})"
    
#     def __del__(self):
#         "عند مسح  obj من `ذاكرة"
#         print(f"Point({self.x},{self.y}) is being destroyed")

    def __add__(self,other):
        x=self.x + other.x
        y=self.y + other.y
        return Point(x,y)
    #def __sub__()
    #def __mul__()
    #def __truediv__()
    #def __floordiv__()
    #def __mod__()
    

# p1=Point(4,8)
# #print(p1.__str__())
# print(str(p1))
# print(repr(p1))
# del p1
p1 = Point(5,10)

p2 = Point(6,12)

print(p1 + p2)
print(dir(Point))
#def __eq__ للمساواة
#def __nq__ احداهما لا يساوي الاخر 
#def __gt__ للاكبر 
#def __ge__ للاكبر و يساوي 
#def __lt__ للاصغر
#def __le__ للاصغر ويساوي










