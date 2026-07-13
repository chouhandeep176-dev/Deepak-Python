
''' deleting object using 'del' keyword '''

class employee:
    
    company = "Amazone"
    
    def __init__(self, name, id, salary):
        self.name = name 
        self.id = id 
        self.salary = salary 
        
    def introduce(self):
        print(f"Hello, my name is {self.name} and my id is {self.id}.") # obj attr
        print(f"I work at {employee.company}") # class atrr


e1 = employee("deepak", 123, "100000000")

# delete attr -->
e1.introduce()
del e1.name
del e1.id
del e1.salary

del e1.introduce

# e1.introduce() #error 