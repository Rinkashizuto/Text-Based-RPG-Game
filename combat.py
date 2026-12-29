import random

from characters import selected_player, Goblin

# Fight(player_character, monster_character)
#     Choose option 1,2,3
#     option must be int if not integer then handle error input.
# user can only do one thing per turn
#     case 1 : fight
#         press to atk
#         damage is randomize
#         monsterhp - damage
#         print dmg output

#         if monsterhp is not 0
#             damage random
#             playerhp - dmage
#             print dmg output
#    Heal(player_inventory)
#             display inventory
#             select which number to use as healing.
#             playerhp += healing_amount of item
#             end turn

# Run(player):
#     there is a 40% chance that running fails.
#     if run then user runs. and gets back to the menu.


def Fight(player, monster):
    options = [1, 2, 3]
    while player["hp"] > 0 and monster["hp"] > 0:
        raw = input("Select Action : (1 = Attack, 2 = Heal, 3 = Run):").strip()
        try:
            action = int(raw)
        except ValueError:
            print("Please Enter a valid number")
            continue
        if action not in options:
            print("Enter a number from selections only.")
            continue

        if action == 1:
            input("Press To Attack")
            attack_dmg = random.randint(10, 30)
            monster["hp"] = max(0, monster["hp"] - attack_dmg)
            print(f"Damage Dealt : {attack_dmg}, Monster HP: {monster['hp']}")

            if monster["hp"] <= 0:
                monster_name = monster.get("name", "Monster")
                print(f"{monster_name} defeated!")
                return True

            damage = random.randint(5, 15)
            player["hp"] = max(0, player["hp"] - damage)
            print(f"Monster Damage Dealt : {damage}, Your HP : {player['hp']}")

            if player["hp"] <= 0:
                player_name = player.get("name", "Player")
                print(f"{player_name} defeated!")
                return False

        elif action == 2:
            if not player["inventory"]:
                print("Inventory is empty.")
                continue

            print("Select an item:")
            for number, item in enumerate(player["inventory"], start=1):
                print(f"{number}. {item["name"]}")

            try:
                selection = int(input("Item number: ").strip())
            except ValueError:
                print("Please enter a valid number.")
                continue

            if selection < 1 or selection > len(player["inventory"]):
                print("Invalid inventory selection.")
                continue

                selected_item = player["inventory"][selection - 1]
                healing = selected_item["heal"]
                player["hp"] = min(player["max_hp"], player["hp"] + healing)

                print(
                    f"Used {selected_item['name']}. HP: {player['hp']}/{player['max_hp']}"
                )

                player["inventory"].pop(selection - 1)

            elif action == 3:
                pass

    if monster["hp"] <= 0:
        return True
    return False


if __name__ == "__main__":
    Fight(selected_player, Goblin)
