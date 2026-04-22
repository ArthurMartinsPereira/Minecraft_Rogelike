import random
from status import Poison, OnFire, Slowness


class Ability:
    def __init__(self, nome):
        self.nome = nome

    def use(self, user, target):
        pass


# ==== PLAYER ====

class CriticalStrike(Ability):
    def __init__(self):
        super().__init__("Golpe Crítico")

    def use(self, user, target):
        dmg = int(user.attack * 1.6)
        dealt = target.take_damage(dmg)
        user.current_speed -= 3
        print(f"{user.name} usou {self.nome} e causou {dealt} de dano!")


# ==== MOBS ====

class ChargeExplosion(Ability):
    def __init__(self):
        super().__init__("Explosão")
        self.charged = False

    def use(self, user, target):
        if not self.charged:
            print("O Creeper está carregando.")
            self.charged = True
        else:
            print("💥 BOOOOM!!!")
            target.hp = max(0, target.hp - user.attack * 3)
            user.hp = 0


class FireBall(Ability):
    def __init__(self):
        super().__init__("Bola de Fogo")

    def use(self, user, target):
        print("O Blaze dispara bolas de fogo.")
        target.hp = max(0, target.hp - user.attack)
        target.apply_status(OnFire(3, 3))
        print(f"{target.name} está pegando fogo!")


class SlownessArrow(Ability):
    def __init__(self):
        super().__init__("Flecha de Lentidão")

    def use(self, user, target):
        print(f"{target.name} é atingido por uma flecha de lentidão.")
        target.hp = max(0, target.hp - user.attack * 1.5)
        target.apply_status(Slowness(3, 2))
        print("Você fica lento.")


class PoisonBite(Ability):
    def __init__(self):
        super().__init__("Mordida Venenosa")

    def use(self, user, target):
        print(f"{user.name} mordeu e envenenou {target.name}.")
        target.hp -= user.attack
        target.apply_status(Poison(2, 3))
