class Item:
    def __init__(self, name, description):
        self.name = name
        self.description = description

    def use(self, player):
        pass


class HealingPotion(Item):
    def __init__(self, amount):
        super().__init__("Poção de Cura", f"Cura {amount} de vida.")
        self.amount = amount

    def use(self, player):
        player.heal(self.amount)
        print(f"Você recuperou {self.amount} de vida.")


# === Equipamentos ===

class Equipament(Item):
    def __init__(self, name, description):
        super().__init__(name, description)

    def equip(self, player):
        pass


class Weapon(Equipament):
    def __init__(self, name, damage, speed_bonus=0):
        super().__init__(name, f"+{damage} dano | {speed_bonus} velocidade.")
        self.damage = damage
        self.speed_bonus = speed_bonus

    def equip(self, player):
        if player.equipament["weapon"]:
            old = player.equipament["weapon"]
            player.attack -= old.damage
            player.speed -= old.speed_bonus

        player.equipament["weapon"] = self
        player.attack += self.damage
        player.speed += self.speed_bonus
        print(f"{self.name} equipada!")


class Armor(Equipament):
    def __init__(self, name, defence, hp_bonus=0):
        super().__init__(name, f"+ {int(defence * 100)}% defesa | +{hp_bonus} vida")
        self.defence = defence
        self.hp_bonus = hp_bonus

    def equip(self, player):
        if player.equipament["armor"]:
            old = player.equipament["armor"]
            player.defense -= old.defence
            player.hp -= old.hp_bonus

        player.equipament["armor"] = self
        player.defense += self.defence
        player.max_hp += self.hp_bonus
        player.hp += self.hp_bonus

        print(f"{self.name} equipada!")