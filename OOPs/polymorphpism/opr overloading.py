
class Player:
    
    def __init__(self, inventary):
        self.inventary = inventary
        Player.health = ["*", "*", "*", "*", "*"]
        
    def info(self):
        print(f"inventary : {self.inventary}")
        print(f"health : {self.health}", end="\n\n")

alex = Player(["sword", "food"])

alex.info()

alex.health = alex.health + 1