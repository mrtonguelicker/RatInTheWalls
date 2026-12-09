"""
combat system for Rat in the Walls.

handles turn based combat between the player and enemies.
"""

import time
import random
from enemies import Enemy

def calculate_damage(attacker_attack, defender_def): 
    """Calculate damage dealt with randomness, minimum of 1."""
    
    base = attacker_attack - defender_def
    damage = base + random.randint(-3, 3)
    return max(1, damage)

def combat(player, enemy): 
    """Run a turn-based combat loop between the player and an enemy.
    
    Returns True if the player wins, False otherwise.
    """
    
    if enemy.ascii_art: 
        print(enemy.ascii_art)
    print(f"\nA {enemy.name} appears!")
    time.sleep(0.5)
    print(f"{enemy.name} - HP: {enemy.health}")
    
    while player.is_alive() and enemy.is_alive(): 
        print(f"\n[{player}] vs [{enemy.name} - HP: {enemy.health}]")
        print("(1) Attack")
        print("(2) Heal")
        print("(3) Run")

        choice = input ("Choose: ").strip()

        if choice == "1": 
            dmg = calculate_damage(player.attack, enemy.defense)
            enemy.take_damage(dmg)
            print(f"\nYou hit {enemy.name} for {dmg} damage!")
            time.sleep(0.3)
    
        elif choice == "2": 
            player.heal(15)

        elif choice == "3": 
            print("You ran away!")
            return False
        
        else: 
            print("Invalid choice.")
        
        # enemy's turn
        # if enemy is alive
        if enemy.is_alive(): 
            dmg = calculate_damage(enemy.attack, player.defense)
            player.take_damage(dmg)
            print(f"{enemy.name} hits you for {dmg} damage")
            time.sleep(0.3)
            

    if player.is_alive(): 
        print(f"\nYou defeated the {enemy.name}!\n")
        time.sleep(0.5)
        return True
    else:
        print("\nGame Over.")
        time.sleep(1)
        return False 

