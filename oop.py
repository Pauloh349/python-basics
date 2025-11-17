class Student:
        # define a constructor
    def __init__(self,name,score):
         self.name = name
         self.score = score

    # define a method
    def display(self):
        print(f"Name: {self.name} Score: {self.score}")

    # define a method to check if student passes

    def check_score(self):
         return self.score >=50

# create objects
s1 = Student("John",10)
s2 = Student("Paul",60)

#use methods
s1.display()
print(f"passed status: {s1.check_score()}")

s2.display()
print(f"passed status: {s2.check_score()}")