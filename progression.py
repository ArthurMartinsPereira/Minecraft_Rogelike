import random


class Perk:
    def __init__(self, name, description, apply_effect):
        self.name = name
        self.description = description
        self.apply_effect = apply_effect

    def apply(self, player):
        self.apply_effect(player)


# ==== Perks ====

def perk_more_hp(player):
    player.max_hp += 3
    player.hp += 3


def perk_more_dmg(player):
    player.attack += 2


def perk_more_spd(player):
    player.speed += 1
    player.current_speed += 1


def perk_more_def(player):
    player.defense += 2


def perk_lifesteal(player):
    player.livesteal = getattr(player, "lifesteal", 0) + 0.05


ALL_PERKS = [
    Perk("Reforço de Vida", "HP Máximo +3", perk_more_hp),
    Perk("Braços Fortes", "Ataque +2", perk_more_dmg),
    Perk("Aumento de Resistência", "Defesa +2", perk_more_def),
    Perk("Agilidade", "Velocidade +1", perk_more_spd),
    Perk("Vampirismo", "5% do dano vira cura", perk_lifesteal)
]


def offer_perks(player, amount=3):
    options = random.sample(ALL_PERKS, k=amount)
    while True:
        print("--- Escolha um Aprimoramento ---")
        for i, perk in enumerate(options):
            print(f"{i+1} - {perk.name} - {perk.description}")

        try:
            choice = int(input("> ")) - 1
            if 0 <= choice < len(options):
                selected = options[choice]
                selected.apply(player)
                print(f"\n Você escolheu {selected.name}!")
                return
            else:
                print("Escolha inválida!")

        except ValueError:
            print("Digite um número.")


