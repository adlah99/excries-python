from datetime import date
class Student:

    school_name="The ARC Schoo"
    nb_students=0

    def __init__(self,Name,Last_Name,age):
        #instance method
        self.name=Name
        self.last_name=Last_Name
        #self.brith_year=brith_year
        self.age= age 
        Student.nb_students+=1

    @classmethod
    def from_brith_year(cls,name,last_name,brith_year):
        # alternative constractor
        age = Student.calculate_age(brith_year)
        return cls(name,last_name,age)
    @classmethod
    def set_school_name(cls,school_name):

        cls.school_name= school_name

    @classmethod
    def get_school_name(cls):
        return cls.school_name
    @classmethod
    def get_nb_students(cls):
        return cls.nb_students


    def display_info(self):

        print("---------------------------------->")
        print(f"name:{self.name}\nLast_Name:{self.last_name}\n")
        print(f"Age :{self.age}")
        print("Age:",Student.calculate_age(self.age))
    @staticmethod
    def calculate_age(brithy_year):
        age = date.today().year - brithy_year
        return age
    @staticmethod
    def greeting():
        print("*************************************") 
        print("Welcome, We're glad you joined us!")   
        print("*************************************")    
        

student1= Student("Ahmed","mater",1999)
student2= Student("adlah","hamdan",1998)
student3= Student.from_brith_year("malek","mher",2000)
Student.set_school_name("Two.pi")
print("School Name:", Student.get_school_name())
print("Number Students:", Student.get_nb_students())
student3.display_info()
student1.display_info()
student2.display_info()
Student.greeting()