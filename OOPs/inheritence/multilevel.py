
''' Multilevel inheritence '''

class A:
    def __init__(self, data_A):
        
        self.data_A = data_A
        print("Class A : ", self.data_A)

class B(A):
    def __init__(self, data_B, data_A):
        super().__init__(data_A) # invoke constructor of parent class "A"
        
        self.data_B = data_B
        print("Class B : ", self.data_B)

class C(B):
    def __init__(self, data_C, data_B, data_A):
        super().__init__(data_B, data_A) # invoke constructor of parent class "B"
        
        self.data_C = data_C
        print("Class C : ", self.data_C)


obj = C("C", "B", "A")