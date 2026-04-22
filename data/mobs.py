from entities import Mob
from abilities import ChargeExplosion


def slime():
    return Mob("Slime", 12, 2, 0, 2, 6)


def poison_spider():
    return Mob("Aranha da Caverna", 15, 3, 0.1, 4, 11)


def zombie():
    return Mob("Zumbi", 20, 3, 0.2, 2, 10)


def skeleton():
    return Mob("Esqueleto", 18, 4, 0.15, 4, 12)


def stray():
    return Mob("Stray", 18, 4, 0.15, 4, 14)


def blaze():
    return Mob("Blaze", 22, 3, 0.3, 4, 17)


def creeper():
    return Mob("Creeper", 25, 3, 0.2, 2, 15)
