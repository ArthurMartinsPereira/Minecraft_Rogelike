import random


def choose_action(player):
    print("\nSeu Turno:")
    print("1- Atacar")
    print("2- Defender")
    print("3- Usar Poção")
    print("4- Habilidades")
    print("5- Equipamentos")

    return input("> ")


def player_turn(player, enemy):
    choice = choose_action(player)

    if choice == "1":
        dmg = enemy.take_damage(player.attack)
        print(f"Você causou {dmg} de dano!")
        if player.lifesteal > 0 and dmg > 0:
            heal = int(dmg * player.lifesteal)
            player.heal(heal)
            print(f"Você drenou {heal} de vida.")

    elif choice == "2":
        player.is_defending = True
        print("Você assume uma postura defensiva.")

    elif choice == "3":
        if player.potions > 0:
            cura = int(player.max_hp / 2)
            player.heal(cura)
            player.potions -= 1
            print("Você usou uma poção.")
        else:
            print("Você está sem poções!")

    elif choice == "4":
        if not player.abilities:
            print("Você não possuí habilidades.")
            return player_turn(player, enemy)

        for i, ab in enumerate(player.abilities):
            print(f"{i+1} - {ab.name}")

        pick = int(input("> ")) - 1
        player.abilities[pick].use(player, enemy)

    elif choice == "5":
        open_inventory(player)

    else:
        print("Ação inválida!")
        return player_turn(player, enemy)


def open_inventory(player):
    if not player.inventory:
        print("Inventário vazio...")
        return

    for i, item in enumerate(player.inventory):
        print(f"{i+1} - {item.name} | {item.description}")

    print("0 - Voltar")
    choice = int(input("> "))
    if choice == "0":
        return

    item = player.inventory[choice-1]
    if hasattr(item, "equip"):
        item.equip(player)
    else:
        item.use(player)
        player.inventory.pop(choice-1)


def enemy_turn(enemy, player):
    print(f"Turno de {enemy.name}")
    if enemy.abilities and random.random() < 0.5:
        random.choice(enemy.abilities).use(enemy, player)
    else:
        dmg = player.take_damage(enemy.attack)
        print(f"{enemy.name} causou {dmg} de dano")
