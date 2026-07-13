
''' create a student class that takes name & marks of three subjects,
then create a method to calc average '''

class Student:
    
    # constructor -->
    def __init__(self, name, marksList):
        self.name = name
        self.marksList = marksList
        
    # method / member function -->
    def avg(self): # self : ref to current object
        
        n = len(self.marksList)
        
        totalMarks = 0
        for item in self.marksList:
            totalMarks += item
            
        return (totalMarks/n)
        
# creating an object -->
s1 = Student("deepak", [90, 90, 90, 89, 90]) 

# accessing attributes of Student -->
print(f"name of Student is {s1.name}")
print(f"marks of Student are {s1.marksList}")

# accessing method of Student -->
print(f"Average of marks is {s1.avg()}")
