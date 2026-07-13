
''' ovbject methods '''

class Car:
    
    def __init__(self, wheels, color):
        self.wheels = wheels
        self.color = color
        
    # "object method" as it is using attr of current object using 'self'
    def info(self):
        print(f"color of this car is {self.color}")
        print(f"this car has {self.wheels} wheels", end="\n\n")

scorpio = Car(4, "black")
chottaHathi = Car(6, "white")
truck = Car(12, "grey")

scorpio.info()
chottaHathi.info()
truck.info()
