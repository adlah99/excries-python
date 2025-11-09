
class Movie(object):
    def __init__(self,name,year,director):
        self.name=name
        self.year=year
        self.director=director
    def display_info(self):
        print(f"The movie {self.name} was released in {self.year} by {self.director}")

movie1=Movie("inception",2010,"christopher Nolan")
print(f"Name :{movie1.name}\nYear :{movie1.year}\nDirector :{movie1.director}")


   
