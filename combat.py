"""
combat system for Rat in the Walls.

handles turn based combat between the player and enemies.
"""

import random

#temporary enemy class for testing
#remove when actual enemy class is made
class Enemy:
    def __init__(self, name, health, atk, defense): 
         self.name = name 
         self.health = health
         self.atk = atk 
         self.defense = defense

    def is_alive(self): 
        return self.health > 0
    
    def take_damage(self, amount): 
        self.health = max (0, self.health - amount)

def calculate_damage(attacker_atk, defender_def): 
    # random damage, minimum is 1
    
    base = attacker_atk - defender_def
    damage = base + random.randint(-3, 3)
    return max(1, damage)

def combat(player, enemy): 
    print(f"\nA {enemy.name} appears!")
    print(f"{enemy.name} - HP: {enemy.health}")
    
    while player.is_alive() and enemy.is_alive(): 
        print(f"\n[{player}] vs [{enemy.name} - HP: {enemy.health}]")
        print("(1) Attack")
        print("(2) Heal")
        print("(3) Run")

        choice = input ("Choose: ").strip()

        if choice == "1": 
            dmg = calculate_damage(player.atk, enemy.defense)
            enemy.take_damage(dmg)
            print(f"You hit {enemy.name} for {dmg} damage!")
    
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
            dmg = calculate_damage(enemy.atk, player.defense)
            player.take_damage(dmg)
            print(f"{enemy.name} hits you for {dmg} damage")
            

    if player.is_alive(): 
        print(f"\nYou defeated the {enemy.name}!")
        return True
    else:
        print("\nGame Over.")
        return False 

