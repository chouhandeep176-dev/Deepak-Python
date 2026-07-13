
''' Static methods '''

class Student:
    
    def __init__(self, name, roll):
        self.name = name
        self.roll = roll
    
    # Static method ->
    @staticmethod       # decorator 
    def introduce():
        print("Hello, I am a student :)")
        
    def introduceStudent(self):
        print(f"Hello, I am a student :), my name is {self.name}")

s1 = Student("deepak", 914)
s1.introduce()
s1.introduceStudent()