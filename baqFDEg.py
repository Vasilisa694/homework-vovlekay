class GameCharacter:
    def __init__(self, name, health=100, damage=10):
        self.__name = name
        self.__health = health
        self.damage = damage

    def get_name(self):
        return self.__name

    def get_health(self):
        return self.__health

    def set_health(self, value):
        self.__health = max(0, min(100, value))

    def attack(self, target):
        print(f"{self.__name} атакует {target.get_name()} на {self.damage} урона!")
        target.set_health(target.get_health() - self.damage)

    def print_status(self):
        print(f"Персонаж: {self.__name} | Здоровье: {self.__health} HP")



class Warrior(GameCharacter):
    def __init__(self, name, armor=5):
        super().__init__(name, health=100, damage=20)
        self.armor = armor



class Mage(GameCharacter):
    def heal(self):
        print(f"{self.get_name()} лечит себя на 20 HP!")
        self.set_health(self.get_health() + 20)



arthur = Warrior("Король Артур")
merlin = Mage("Мерлин")

arthur.attack(merlin)
merlin.print_status()

merlin.heal()
merlin.print_status()


