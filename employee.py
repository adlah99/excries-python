class Employee :
    def __init__ (self,name,role,base_salary ):
        self.name=name
        self.role=role
        self.base_salary=base_salary

    def display_info(self):
        print(f"{self.name} is a{self.role}")

    def get_salary(self):
        return self.base_salary

class Developer(Employee):
    hour_pay=25
    def __init__ (self,name,base_salary,add_hours):
        super().__init__(name,"Developer",base_salary)
        self.add_hours=add_hours
        

    def get_salary(self):
        salary= self.base_salary + self.add_hours*Developer.hour_pay
        return salary

class Manager(Employee):
    def __init__ (self,name,base_salary,bouns):
        super().__init__(name,"Manager",base_salary)
        self.bouns=bouns

    def get_salary(self):
        salary=self.base_salary+self.bouns
        return salary
    
emp1=Employee("khadija","secretary",2500)
emp1.display_info()
print("salary :",emp1.get_salary())
emp2=Manager("Ahmed",3500,1000)
emp2.display_info()
print("salary :",emp2.get_salary())
emp3=Developer("zied",3000,30)
emp3.display_info()
print("salary :",emp3.get_salary())

