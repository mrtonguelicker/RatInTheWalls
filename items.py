"""
items.py

Item system for Rat in the Walls.

Handles:
- Item creation
- Healing items
- Weapon items
- Utility items
- Inventory item usage
"""


class Item:
    """
    Generic item class.

    Attributes:
        name (str): item name
        item_type (str): healing, weapon, utility
        value (int): effect strength
        description (str): item description
    """

    def __init__(self, name, item_type, value, description):
        self.name = name
        self.item_type = item_type
        self.value = value
        self.description = description

    def use(self, player):
        """
        Apply the item's effect to a player.

        Returns:
            bool: 
            True = remove item from inventory
            False = keep item
        """

        if self.item_type == "healing":
            
            print (f"\nYou drink the {self.name}...")
            player.heal(self.value)

            return True
        
        elif self.item_type == "weapon":

            player.atk += self.value

            print(f"\nYou equip the {self.name}.")
            print(f"Attack increased by {self.value}.")

            return False

        elif self.item_type == "utility":

            print (f"\nYou use the {self.name}, but nothing happens.")

            return False

        else:

            print ("\nThe item has no effect.")

            return False

        def inspect(self):
            """
            Return a formatted item description.
            """

            return (
                f"{self.name}\n"
                f"Type: {self.item_type}\n"
                f"{self.description}"
            )

        def 


    # ================================================
    # HEALING ITEMS
    # ================================================

    SMALL_POTION = Item(
        "Small Potion",
        "healing",
        20,
        "Restores 20 HP."
    )

    LARGE_POTION = Item(
        "Large Potion",
        "healing",
        50,
        "Restores 50 HP."
    )