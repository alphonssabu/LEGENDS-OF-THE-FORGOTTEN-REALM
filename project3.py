import random
# LEGENDS OF THE FORGOTTEN REALM

# Tuple: class names
CLASSES = ("Warrior", "Mage", "Archer", "Assassin")

# Dictionary: enemy information
ENEMIES = {
    "Goblin": {"hp": 40, "attack": 8, "gold": 10},
    "Wolf": {"hp": 50, "attack": 10, "gold": 15},
    "Skeleton": {"hp": 60, "attack": 12, "gold": 20},
    "Orc": {"hp": 90, "attack": 16, "gold": 30},
    "Dark Knight": {"hp": 120, "attack": 20, "gold": 45}
}

# List: potions available to the player
POTIONS = ["Small Health Potion", "Large Health Potion", "Mana Potion"]

# Text file used to save/load player progress
SAVE_FILE = "realm_save.txt"


def create_player():
    """Create a new player and return a dictionary."""
    name = input("Enter your hero name: ").strip()

    if name == "":
        name = "Hero"

    print("\nChoose your class:")
    for number, class_name in enumerate(CLASSES, start=1):
        print(number, class_name)

    while True:
        try:
            choice = int(input("Enter class number (1-4): "))
            if 1 <= choice <= len(CLASSES):
                break
            print("Please choose a number from 1 to 4.")
        except ValueError:
            print("Invalid input. Please enter a number.")

    selected_class = CLASSES[choice - 1]

    # Conditional statements set class-specific stats
    if selected_class == "Warrior":
        hp, attack, mana = 120, 18, 20
    elif selected_class == "Mage":
        hp, attack, mana = 80, 25, 80
    elif selected_class == "Archer":
        hp, attack, mana = 95, 20, 45
    else:
        hp, attack, mana = 75, 28, 40

    player = {
        "name": name,
        "class": selected_class,
        "level": 1,
        "exp": 0,
        "hp": hp,
        "max_hp": hp,
        "attack": attack,
        "mana": mana,
        "max_mana": mana,
        "gold": 25,
        "potions": 2,
        "enemies_defeated": 0
    }

    print("\nWelcome,", name, "the", selected_class + "!")
    return player


def show_stats(player):
    print("\n========== HERO STATS ==========")
    print("Name:", player["name"])
    print("Class:", player["class"])
    print("Level:", player["level"])
    print("EXP:", player["exp"])
    print("HP:", player["hp"], "/", player["max_hp"])
    print("Attack:", player["attack"])
    print("Mana:", player["mana"], "/", player["max_mana"])
    print("Gold:", player["gold"])
    print("Potions:", player["potions"])
    print("Enemies defeated:", player["enemies_defeated"])
    print("===============================")


def level_up(player):
    # Loop handles repeated level-ups if enough EXP is earned
    while player["exp"] >= player["level"] * 50:
        player["exp"] -= player["level"] * 50
        player["level"] += 1
        player["max_hp"] += 20
        player["hp"] = player["max_hp"]
        player["attack"] += 5
        player["max_mana"] += 10
        player["mana"] = player["max_mana"]
        print("\nLEVEL UP! You are now level", player["level"])


def battle(player):
    enemy_name = random.choice(list(ENEMIES.keys()))
    enemy = ENEMIES[enemy_name].copy()

    # Enemy stats scale with player level
    enemy["hp"] += (player["level"] - 1) * 10
    enemy["attack"] += (player["level"] - 1) * 2

    print("\nA", enemy_name, "appears!")
    print("Enemy HP:", enemy["hp"])

    defending = False

    while enemy["hp"] > 0 and player["hp"] > 0:
        print("\n----- YOUR TURN -----")
        print("1. Attack")
        print("2. Class Skill")
        print("3. Use Potion")
        print("4. Defend")
        print("5. Run")

        try:
            action = int(input("Choose action: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if action == 1:
            damage = random.randint(player["attack"] - 3, player["attack"] + 5)
            enemy["hp"] -= damage
            print("You attack for", damage, "damage!")

        elif action == 2:
            if player["mana"] >= 10:
                player["mana"] -= 10
                damage = player["attack"] * 2
                enemy["hp"] -= damage
                print(player["class"], "skill deals", damage, "damage!")
            else:
                print("Not enough mana!")

        elif action == 3:
            if player["potions"] > 0:
                player["potions"] -= 1
                player["hp"] = min(player["max_hp"], player["hp"] + 40)
                print("Potion used. HP:", player["hp"])
            else:
                print("You have no potions!")

        elif action == 4:
            defending = True
            print("You defend. Next damage is reduced.")

        elif action == 5:
            if random.randint(1, 100) <= 50:
                print("You escaped safely!")
                return
            print("Escape failed!")

        else:
            print("Invalid action.")
            continue

        if enemy["hp"] <= 0:
            break

        enemy_damage = random.randint(max(1, enemy["attack"] - 3), enemy["attack"])
        if defending:
            enemy_damage //= 2
            defending = False

        player["hp"] -= enemy_damage
        print(enemy_name, "attacks for", enemy_damage, "damage.")
        print("Your HP:", max(0, player["hp"]))

    if player["hp"] > 0:
        print("\nYou defeated", enemy_name + "!")
        player["gold"] += enemy["gold"]
        player["exp"] += 25
        player["enemies_defeated"] += 1

        if random.randint(1, 100) <= 30:
            player["potions"] += 1
            print("The enemy dropped a potion!")

        print("Gold earned:", enemy["gold"])
        level_up(player)
    else:
        player["hp"] = 0
        print("\nGAME OVER! Your hero has fallen.")


def visit_shop(player):
    print("\n====== VILLAGE SHOP ======")
    print("1. Buy Health Potion (20 gold)")
    print("2. Buy Weapon Upgrade (60 gold)")
    print("3. Leave Shop")

    try:
        choice = int(input("Choose: "))
    except ValueError:
        print("Please enter a number.")
        return

    if choice == 1:
        if player["gold"] >= 20:
            player["gold"] -= 20
            player["potions"] += 1
            print("Potion purchased!")
        else:
            print("Not enough gold.")

    elif choice == 2:
        if player["gold"] >= 60:
            player["gold"] -= 60
            player["attack"] += 8
            print("Weapon upgraded! Attack increased.")
        else:
            print("Not enough gold.")

    elif choice == 3:
        print("Leaving shop.")
    else:
        print("Invalid choice.")


def save_game(player):
    # Text file handling: write player details as text
    try:
        with open(SAVE_FILE, "w") as file:
            for key, value in player.items():
                file.write(str(key) + ":" + str(value) + "\n")
        print("Game saved to", SAVE_FILE)
    except OSError:
        print("Unable to save the game.")


def load_game():
    # Text file handling: read saved player details
    player = {}

    try:
        with open(SAVE_FILE, "r") as file:
            for line in file:
                key, value = line.strip().split(":", 1)

                # Convert numeric values back to integers
                if value.isdigit():
                    value = int(value)

                player[key] = value

        # Ensure save file contains expected player data
        required_keys = ("name", "class", "level", "exp", "hp", "max_hp",
                         "attack", "mana", "max_mana", "gold", "potions",
                         "enemies_defeated")

        for key in required_keys:
            if key not in player:
                raise ValueError("Save file is incomplete.")

        print("Game loaded successfully!")
        return player

    except FileNotFoundError:
        print("No saved game found.")
    except (ValueError, OSError):
        print("Save file is invalid or could not be read.")

    return None


def game_loop(player):
    # Main game loop
    while player["hp"] > 0:
        print("\n====== FORGOTTEN REALM ======")
        print("1. Explore and Battle")
        print("2. Visit Shop")
        print("3. View Stats")
        print("4. Save Game")
        print("5. Main Menu")

        try:
            choice = int(input("Choose: "))
        except ValueError:
            print("Please enter a number.")
            continue

        if choice == 1:
            battle(player)
        elif choice == 2:
            visit_shop(player)
        elif choice == 3:
            show_stats(player)
        elif choice == 4:
            save_game(player)
        elif choice == 5:
            break
        else:
            print("Invalid choice.")

    if player["hp"] <= 0:
        print("\n========== GAME OVER ==========")
        show_stats(player)


def main():
    # Main menu
    while True:
        print("\n================================")
        print(" LEGENDS OF THE FORGOTTEN REALM")
        print("================================")
        print("1. New Game")
        print("2. Continue")
        print("3. Instructions")
        print("4. Exit")

        try:
            choice = int(input("Select: "))
        except ValueError:
            print("Please enter a number.")
            continue

        if choice == 1:
            player = create_player()
            game_loop(player)

        elif choice == 2:
            player = load_game()
            if player is not None:
                game_loop(player)

        elif choice == 3:
            print("\nExplore, battle enemies, earn gold and EXP.")
            print("Use potions to restore HP.")
            print("Defeat enemies and level up your hero.")

        elif choice == 4:
            print("Thank you for playing!")
            break

        else:
            print("Invalid choice. Select 1-4.")


# Start the program
if __name__ == "_main_":
    main()