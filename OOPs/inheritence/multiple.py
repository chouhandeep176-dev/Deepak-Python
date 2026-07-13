
''' Multiple inheritence '''

class parent_1:
    
    def __init__(self):
        print("parent one")

class parent_2:
    
    def __init__(self):
        print("parent two")
        
class child(parent_2, parent_1):
    
    def __init__(self, data):
        
        super().__init__()
        
        print("child class")

obj = child("child")
        