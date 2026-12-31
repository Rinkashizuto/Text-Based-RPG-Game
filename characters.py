from dataclasses import dataclass, field


@dataclass
class Character:
    name: str
    hp: int = 100
    max_hp: int = 100
    gold: int = 0
    xp: int = 0
    level: int = 1
    inventory: list = field(default_factory=list)


class Player(Character):
    pass


class Warrior(Player):
    def __init__(self):
        super().__init__(name="Warrior")


class Mage(Player):
    def __init__(self):
        super().__init__(name="Mage")


class Goblin(Character):
    def __init__(self):
        super().__init__(name="Goblin")


Players = {
    "Warrior": Warrior,
    "Mage": Mage,
}


def select_character():
    print("Select your character:")
    player_classes = list(Players.values())

    for number, player_class in enumerate(player_classes, start=1):
        print(f"{number}. {player_class().name}")

    while True:
        try:
            selection = int(input("Character number: ").strip())
        except ValueError:
            print("Please enter a valid character number.")
            continue

        if 1 <= selection <= len(player_classes):
            selected = player_classes[selection - 1]()
            print(f"You selected {selected.name}.")
            return selected

        print("Enter a number from the character selections.")


selected_player = Warrior()