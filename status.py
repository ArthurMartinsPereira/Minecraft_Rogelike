class StatusEffect:
    def __init__(self, name, duration):
        self.name = name
        self.duration = duration

    def apply(self, target):
        self.duration -= 1


class Poison(StatusEffect):
    def __init__(self, damage, duration=3):
        super().__init__("Veneno", duration)
        self.damage = damage

    def apply(self, target):
        print(f"{target.name} sofre {self.damage} de dano por veneno.")
        target.take_damage(self.damage)
        self.duration -= 1


class OnFire(StatusEffect):
    def __init__(self, damage, duration=4):
        super().__init__("Fogo", duration)
        self.damage = damage

    def apply(self, target):
        print(f"{target.name} sofre {self.damage} de dano de fogo.")
        target.take_damage(self.damage)
        self.duration -= 1


class Slowness(StatusEffect):
    def __init__(self, reduction, duration):
        super().__init__("Lentidão", duration)
        self.reduction = reduction

    def apply(self, target):
        target.currtent_speed = max(0, target.currtent_speed - self.reduction)
        print(f"{target.name} perde {self.reduction} pontos de velocidade.")
        self.duration -= 1

