class Garage:
    def __init__(self,name,capacity):

        self.name=name
        self.capacity=capacity
        self.cars=[]

    def add(self,car):
        if len(self.cars)<self.capacity:
            self.cars.append(car)
        else:
            print(f"sorry {self.name} is full")

    def __len__(self):
        return len(self.cars)
    def __getitem__(self,key):
        return self.cars[key]
    def __setitem__(self,key,newvalue):
         self.cars[key] = newvalue
    def __iter__(self):
        return iter(self.cars)
    

gar1=Garage("AUTO Services",5)
gar1.add("mrseds")
gar1.add("jagwr")
gar1.add("VMV")
print(gar1.cars)
print(len(gar1))
print(gar1[2])
gar1[1]="bbww"
print(gar1.cars)
for car in gar1:
    print(car)
    