import random
import sys
import time
from combat import combat, calculate_damage
from enemies import Skeleton, FatRat, DarkKnight, Dragon
from items import use_item, inspect_item, SMALL_POTION, RUSTY_DAGGER, IRON_SWORD
from Room import create_rooms, dark_room, locked_room, skeleton_room, mystery_room, check_mystery_answer, has_item

class Player: 
    
    """ Player class of the game

    Player has: 
        name - string: player's chosen name
        health - integer: current health 
        max_health - integer: max health
        attack - integer: attack power
        defense - integer: def value 
        inventory - list: all the items the player is carrying
        current_room: room that the player is in
    """
    
    def __init__(self, name): 
        #create a new player, with just it's name; everything else is auto defaulted to base values
        
        self.name = name 
        self.health = 100 
        self.max_health = 100 
        self.attack = 10 
        self.defense = 5
        self.inventory = []
        self.current_room = None

    def is_alive(self): 
        #self explanatory, checks if player is alive

        return self.health > 0

    def take_damage(self, amount): 
        #reduce player hp by a given amount

        self.health = max(0, self.health - amount)

        if not self.is_alive():
            print(f"\nUh-oh, {self.name} has fallen...")

    def heal(self, amount): 
        #self explanatory, heal the player by a a given amount

        self.health = min(self.max_health, self.health + amount)

        print(f"\n{self.name} has healed for {amount} HP.({self.health}/{self.max_health})")

    def add_item(self, item): 
        #append item to player's inventory (list)
        
        self.inventory.append(item)
        
        print(f"\nPicked up: {item}")
    
    def show_inventory(self): 
        #display current inventory
        
        if not self.inventory: 
            print("You have nothing in your inventory.")
        else: 
            #prints out the inventory as a list if its not empty

            print("Inventory: ")
            count = 1 
            for i in self.inventory: 
                print(f" {count}.{i}")
                count += 1

    def __str__(self): 
        #return what the player is

        return f"{self.name} - HP: {self.health}/{self.max_health}"

    
def parse_command(user_input): 
    #action = first word, everything else is what the action should be directed towards
    words = user_input.strip().lower().split()

    if not words: 
        return(None, None)

    action = words[0]
    target = None

    #takes "words", and joins everything except the first word in a string called "target"
    if len(words) > 1: 
        target = " ".join(words[1:])
    else: 
        target = None
    
    return(action, target)

def game_loop(player): 
    """Run the main game loop, processing player commands each turn."""
    
    # --help-- 
    #            go <direction> - Move north/south/east/west
    #            look           - Look around the room 
    #            inventory      - Check your inventory 
    #            take <item>    - Pick up item 
    #            attack         - Attack an enemy in the room (cruel)
    #            heal           - Use a HP potion
    #            quit           - Exit game
    
    #main game loop
    print("\nType 'help' for a list of commands.\n")

    while player.is_alive():

        #print room info 
        if player.current_room:
            print(player.current_room)
        
        print(f"\n[{player}]")
        user_input = input("> ")
        action, target = parse_command(user_input)

        if action is None: 
            continue

        elif action == "help": 
            print("\nCommands:")
            print("  go <direction>  - Move north/south/east/west")
            print("  look            - Look around the room")
            print("  inventory       - Check your inventory")
            print("  take <item>     - Pick up an item")
            print("  attack          - Attack an enemy in the room")
            print("  heal            - Use a health potion")
            print("  quit            - Exit the game")

        elif action == "go": 
            if not target: 
                print("Go where? (north, south, east, west)")
            elif target in player.current_room.connections: 
                previous_room = player.current_room
                next_room = player.current_room.connections[target]
                
                #locked room check 
                if next_room.name == "Locked Room" and not next_room.unlocked: 
                    if not has_item(player, "Old Key"):
                        result = locked_room(player)
                        print(result)
                        continue
                    
                    else: 
                        result = locked_room(player)
                        print(result)
                        next_room.unlocked = True
                
                #move player to target 
                player.current_room = next_room
                print(f"\nYou go to the {next_room.name}.")
                time.sleep(0.5)

                #dark room check
                if next_room.name == "Dark Room": 
                    result = dark_room(player)
                    print(result)

                    if not has_item(player, "Torch"):
                        print(f"You stumble back to {previous_room.name}.")
                        time.sleep(0.5)
                        player.current_room = previous_room

                #mystery room check
                elif next_room.name == "Mystery Room":
                    if next_room.enemy and next_room.enemy.is_alive():
                        print("A Dragon blocks your path. You must fight it first.") 
                    else:
                        trigger_riddle(player)
            else: 
                print(f"You can't reach {target} from here.")

        elif action == "look": 
            room = player.current_room
            print(f"\nYou are in the {room.name}.")
            print(room.description)

            if room.connections: 
                print("Exits: " + ", ".join(room.connections.keys()))
            if room.item: 
                print(f"You see: {room.item.name}")
            if room.enemy: 
                print(f"A {room.enemy.name} is here!")

        elif action == "inventory":
            player.show_inventory()
        
        elif action == "take": 
            if not target: 
                print("Take what?")
            elif player.current_room.enemy and player.current_room.enemy.is_alive():
                print("You can't grab that with an enemy in the way.")
            elif player.current_room.item and player.current_room.item.name.lower() == target:
                player.add_item(player.current_room.item)
                player.current_room.item = None
            else:
                print(f"There's no {target} here.")

        elif action == "attack": 
            if player.current_room.enemy and player.current_room.enemy.is_alive():
                won = combat(player, player.current_room.enemy)
                if won: 
                    player.current_room.enemy = None
                    room_name = player.current_room.name
                    
                    if room_name == "Sewers": 
                        player.add_item(SMALL_POTION)
                    elif room_name == "Dark Room": 
                        player.add_item(IRON_SWORD)
                        IRON_SWORD.use(player)
                    elif room_name == "Locked Room": 
                        player.add_item(SMALL_POTION)
                    elif room_name == "Mystery Room": 
                        trigger_riddle(player)

                elif not player.is_alive():
                    break
            else: 
                print("There's nothing to fight here.") 
        
        elif action == "heal": 
            #check for potion  
            if not player.inventory: 
                print("You have nothing to heal with.")
            else: 
                use_item(player, "Small Potion")
        
        elif action == "quit": 
            print("Thanks for playing. Bye for now...")
            sys.exit()

        else: 
            print(f"\nUnknown command: '{action}'. Type 'help' for options.")

def trigger_riddle(player): 
    """Prompt the mystery room riddle and exit the game on correct answer."""

    result = mystery_room(player)
    print(result)
    if has_item(player, "Strange Coin"):
        for attempt in range(3):
            answer = input("Enter the symbol: ").strip()
            if check_mystery_answer(answer): 
                print("\nThe wall crumbles open and light floods in. You solved the mystery!")
                time.sleep(1)
                print(f"\nCongratulations, {player.name}. You escaped the walls.")
                time.sleep(1)
                print("\nThanks for playing RAT IN THE WALLS!")
                sys.exit()
        
            else: 
                if attempt < 2:
                    print("Nothing happens. Try again.") 
                else: 
                    print("\nNothing happens. The symbols remain a mystery.")
                    time.sleep(0.3)
                    print("Perhaps it's best if you come back later.")

def main():
    """Start the game, create the player, and begin the game loop."""

    print("=" * 50)
    print("        RAT IN THE WALLS")
    print("=" * 50)
    print()
    time.sleep(1)

    name = input("Enter your name, adventurer: ")
    if not name: 
        name = "Adventurer"
    name_stripped = name.strip()

    player = Player(name_stripped)
    player.inventory.append(SMALL_POTION)
    player.inventory.append(RUSTY_DAGGER)
    RUSTY_DAGGER.use(player)

    rooms = create_rooms()
    player.current_room = rooms["entrance"]

    print(f"\nWelcome, {player.name}. You feel the walls watching you...")
    time.sleep(1)
    
    #start game loop 
    game_loop(player)
     
if __name__ == "__main__": 
    main()