import random
from progression import offer_perks


class Entity:
    def __init__(self, name, max_hp, attack, defense, speed):
        self.name = name
        self.max_hp = max_hp
        self.hp = max_hp
        self.attack = attack
        self.defense = defense
        self.speed = speed
        self.current_speed = speed
        self.status = []
        self.is_defending = False
        self.acted_this_round = False

    def is_alive(self):
        return self.hp > 0

    def can_act(self):
        return self.current_speed > 0 and self.is_alive()

    def reset_turn(self):
        self.is_defending = False

    def reset_round(self):
        self.current_speed = self.speed
        self.acted_this_round = True

    def dodge(self):
        dodge_chance = min(0.35, self.current_speed * 0.02)
        return random.random() < dodge_chance

    def take_damage(self, amount):
        if self.dodge():
            print(f"{self.name} desviou do ataque!")
            return 0
        reduction = self.defense
        if self.is_defending:
            reduction += 0.25

        damage = int(amount * (1 - reduction))
        self.hp -= damage
        self.hp = max(0, self.hp)
        return damage

    def heal(self, amount):
        self.hp += amount
        if self.hp > self.max_hp:
            self.hp = self.max_hp

    def apply_status(self, status):
        self.status.append(status)

    def process_status(self):
        for s in self.status[:]:
            s.apply(self)
            if s.duration <= 0:
                self.status.remove(s)


class Player(Entity):
    def __init__(self, name):
        super().__init__(name, 20, 3, 0.1, 4)
        self.level = 1
        self.xp = 0
        self.potions = 3
        self.lifesteal = 0
        self.inventory = []
        self.equipament = {
            "weapon": None,
            "armor": None
        }

    def gain_xp(self, amount):
        self.xp += amount
        if self.xp >= self.level * 20:
            self.level_up()

    def level_up(self):
        self.xp -= self.level * 20
        self.level += 1
        self.max_hp += 5
        self.attack += 2
        self.speed += 1
        self.defense += 0.02
        self.hp = self.max_hp
        if self.potions < 3:
            self.potions += 1
        offer_perks(self)
        print(f"{self.name} subiu para o nível {self.level}!")


class Mob(Entity):
    def __init__(self, name, max_hp, attack, defense, speed, xp_reward=10, abilities=None):
        super().__init__(name, max_hp, attack, defense, speed)
        self.xp_reward = xp_reward
        self.abilities = abilities or []
