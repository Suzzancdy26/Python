class Character:
    def __init__(self, name, health):
        self.name = name
        self.health = health

    def stat(self):
        print(f"Name: {self.name}")
        print(f"Health: {self.health}")

class Warrior(Character):
    def attack(self):
        print(f"{self.name} attacks with a sword!")

class Mage(Character):
    def cast_spell(self):
        print(f"{self.name} casts a fireball!")
name1 = input("Enter Warrior name: ")
health1 = int(input("Enter Warrior health: "))

name2 = input("Enter Mage name: ")
health2 = int(input("Enter Mage health: "))

w1 = Warrior(name1, health1)
m1 = Mage(name2, health2)

w1.stat()
m1.stat()

w1.attack()
m1.cast_spell()