
''' class methods --> '''

class Employee:
    
    def __init__(self, id):
        self.id = id
        Employee.salary = 20000
        
    def info(self):
        print(f"this employee id is {self.id} and its salary is {self.salary} :)")
        
    # class method decorator for creating class methods 
    @classmethod
    def inc(cls):
        print(f"salary of all employees : {cls.salary}") 
        cls.salary += 2000
        print(f"salary of all employees after increment: {cls.salary}") 


e1 = Employee(123)
e2 = Employee(236)
e3 = Employee(190)

e1.info()
e2.info()
e3.info()

e1.inc()

e1.info()
e2.info()
e3.info()
