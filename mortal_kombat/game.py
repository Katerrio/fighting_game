class HealthMixIn():
    def take_damage(self, amount):
        if self.health > 0:
            self.health = self.health - amount
            if self.health < 0:
                self.health = 0 

    def heal(self, recovery):
        if self.health > 0:
            self.health = self.health + recovery
            
class AttackMixIn():
    def attack(self, target):
        target.take_damage(self.damage)
            
class Player(HealthMixIn, AttackMixIn):
    def __init__(self, name):
        self.name = name
        self.health = 100
        self.damage = 2
        self.recovery = 4
        self.sword = Sword()
    def attack(self, target):
        target.take_damage(self.damage + self.sword.damage)
        
class Enemy(HealthMixIn, AttackMixIn):
    def __init__(self, name):
        self.name = name
        self.health = 150
        self.damage = 8.5
        
class Sword():
    def __init__(self):
        self.name = "sword"
        self.damage = 10

class Game():
    def __init__(self):
        self.player = Player("Leon Kennedy")
        self.enemy = Enemy("Ethan Winters")
    def run(self):
        while self.player.health > 0 and self.enemy.health > 0:
            self.player.attack(self.enemy)
            print(f"{self.player.name} attacks {self.enemy.name}")
            print(f"{self.enemy.name} health is now {self.enemy.health}")
            self.enemy.attack(self.player)
            print(f"{self.enemy.name} attacks {self.player.name}")
            print(f"{self.player.name} health is now {self.player.health}")
        if self.player.health <= 0 and self.enemy.health <= 0:
            print("A draw has occured")
        elif self.player.health <= 0:
            print(f"{self.enemy.name} has won")
        elif self.enemy.health <= 0:
            print(f"{self.player.name} has won")
            
if __name__ == "__main__":
    game = Game()
    game.run()