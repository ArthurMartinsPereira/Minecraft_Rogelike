from entities import Player
from combat import player_turn, enemy_turn
from data.mobs import zombie, skeleton, slime, stray, blaze, poison_spider
from items import HealingPotion, Weapon, Armor
# from abilities import
import random


def battle(player, enemy):
    player.reset_round()
    enemy.reset_round()
    print(f"\n Um {enemy.name} apereceu!")

    while player.is_alive() and enemy.is_alive():
        print("\n ---------------------")
        print(f"{player.name} - {player.hp}/{player.max_hp} | SPD - {player.current_speed}")
        print(f"{enemy.name} - {enemy.hp}/{enemy.max_hp} | SPD - {enemy.current_speed}")

        player.process_status()
        enemy.process_status()

        if not player.is_alive() or not enemy.is_alive():
            break

        actor, target = turn_order(player, enemy)

        if actor == player:
            player_turn(player, enemy)
        else:
            enemy_turn(enemy, player)

        actor.acted_this_round = True
        actor.current_speed -= 2
        actor.reset_turn()

        if not player.can_act() and not enemy.can_act():
            print("\n🔄 Novo turno!")
            player.reset_round()
            enemy.reset_round()
            continue

    end_battle(player, enemy)


def turn_order(p, e):
    if p.can_act() and e.can_act():
        return (p, e) if p.current_speed >= e.current_speed else (e, p)
    elif p.can_act():
        return p, e
    else:
        return e, p


def end_battle(player, enemy):
    if player.is_alive():
        print(f"\n Você derrotou o(a) {enemy.name}!")
        player.gain_xp(enemy.xp_reward)
        if random.random() < 0.4:
            loot = random.choice([
                HealingPotion(15),
                Weapon("Espada de Pedra", 3),
                Armor("Armadura de Couro", 0.05, 4)
            ])
            player.inventory.append(loot)
            print(f"Você encontrou: {loot.name}")

    else:
        print("\n Você foi derrotado...")


def main():
    player = Player("Steve")

    mobs = [zombie, skeleton, slime, stray, blaze, poison_spider]

    while player.is_alive():
        enemy = random.choice(mobs)()
        battle(player, enemy)
        if input("\n Continuar? (s/n):").lower() != "s":
            break


if __name__ == "__main__":
    main()
