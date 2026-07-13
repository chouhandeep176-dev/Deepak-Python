
''' SInngle level inheritence '''

# Base class ->
class parent:
    
    def __init__(self):
        print("parent class")
        
# Derived class ->
class child(parent):
    
    def __init__(self):
        super().__init__() # 1st invole constructor of parent class
        print("Child class")
        

obj = child()