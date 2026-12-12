class HealthMixIn():
    def take_damage(self, amount):
        if self.health > 0:
            self.health = self.health - amount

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
        
class Enemy(HealthMixIn, AttackMixIn):
    def __init__(self, name):
        self.name = name
        self.health = 150
        self.damage = 8.5
        
class Thanatos(Enemy):
    def __init__(self, name):
        super().__init__(name)