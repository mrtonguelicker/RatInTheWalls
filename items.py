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
        art (str): ASCII artwork
    """

    def __init__(self, name, item_type, value, description, art):
        self.name = name
        self.item_type = item_type
        self.value = value
        self.description = description
        self.art = art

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
                f"{self.art}\n"
                f"{self.name}\n"
                f"Type: {self.item_type}\n"
                f"{self.description}"
            )

    def __str__(self):
         return self.name


# ================================================
# HEALING ITEMS
# ================================================

SMALL_POTION = Item(
    "Small Potion",
    "healing",
    20,
    "A cracked vial containing a red liquid.",
    r"""

   _____
  `.___,'
   (___)
   <   >
    ) (
   /`-.\
  /     \
 / _    _\
:,' `-.' `:
|         |
:         ;
 \       /
  `.___.' 
"""
)

LARGE_POTION = Item(
    "Large Potion",
    "healing",
    50,
    "A potent healing elixir.",
    r"""

   .
  .
 . .
  ...
\~~~~~/
 \   /
  \ /
   V
   |
   |
  ---
"""
)

MOLDY_BREAD = Item(
     "Moldy Bread",
     "healing",
     10,
     "Questionably edible, but restores a little health.",
     r"""

  _.-''''-._
.' *  ~  o  '.
(  +  *   ~  )
 
 | ~  *  o  |
 |__________|
"""
)


# ================================================
# WEAPONS
# ================================================

RUSTY_DAGGER = Item(
     "Rusty Dagger",
     "weapon",
     3,
     "An old blade spotted with rust.",
     r"""

     .-.
     |-|
     |-|
  .--^-^--.
  :_______:
    | |*|
    |.~/|
    |*.-|
     \*/
      V
"""
)

IRON_SWORD = Item(
     "Iron Sword",
     "weapon",
     8,
     "A sturdy sword once carried by a guard.",
     r"""

      /| ________________
O|===|* >________________>
      \|
"""
)

RAT_CLEAVER = Item(
     "Rat Cleaver",
     "weapon",
     12,
     "A brutal chopping blade stained with age.",
     r"""

          ___________
         | ~  *   o  |
.--------|  .   ~  * |
'--------|_*__~____._|
"""
)


# ================================================
# UTILITY ITEMS
# ================================================

OLD_KEY = Item(
     "Old Key",
     "utility",
     0,
     "A tarnished brass key.",
     r"""

  .---.
 / *  |\_______~________
| ()  | __._____   _   _)
 \  ~ |/        | | | |
  `---'         "-" |_|
"""
)

TORCH = Item(
     "Torch",
     "utility",
     0,
     "Its flame keeps the darkness at bay.",
     r"""

   ,,;;;;;,,
 ,;;:::::::;;,
,;;::' , ':::;,
;;::  /(   ::;;
;;:: |  \  ::;;
';;::.\c/.::;;'
 ';:::'-,:::;'
   '';| |;''
      '-,
      | |
      '-,
      | |
      '-,
      | |
      '-,
      | |
     /`"`\
  .-'.  _.'-.
 `._  `    _.'
    `"---"`
"""
)

STRANGE_COIN = Item(
     "Strange Coin",
     "utility",
     0,
     "A strange coin etched with symbols that seem to move.",
     r"""
                    ______________
       __,.,---'''''              '''''---..._
    ,-'    /\    .....:::''::.:    <>         '`-.
   '     o   ...:::... /_\ \ / ...  +   '          `
  |                                                |
  |    x     ''':::'''  *  o  '   /\  .            |
   '-.._   <>     ''''':::..::':     \ /    __,,-'
      '-.._''`---.....______________.....---''__,,-'
           ''`---.....______________.....---''

"""
)


# ================================================
# ITEM FUNCTIONS
# ================================================

def use_item(player, item_name):
    """
    Uses an item from the player's inventory.
    """

    for item in player.inventory:

         if item.name.lower() == item_name.lower():

              consumed = item.use(player)

              if consumed:
                   player.inventory.remove(item)

              return True

    print (f"\nYou do not possess '{item_name}'.")
    return False


def inspect_item(player, item_name):
    """
    Display information about an item.
    """

    for item in player.inventory:
        if item.name.lower() == item_name.lower():
            print("\n" + "=" * 40)
            print(item.inspect())
            print("=" * 40)
            return True

    print(f"\nYou do not possess '{item_name}'.")
    return False


def create_test_inventory():
    """
    Starter inventory for testing.
    """

    return [
        SMALL_POTION,
        MOLDY_BREAD,
        RUSTY_DAGGER
        ]

# test code here (will remove, just testing things)
if __name__ == "__main__":
      
      class TestPlayer:

        def __init__(self):
            self.health = 50
            self.max_health = 100
            self.atk = 10
            self.inventory = []

        def heal(self, amount):
            self.health = min(self.max_health, self.health + amount)
            print (f"Healed to {self.health}/{self.max_health}")

      player = TestPlayer ()

      #Add every item to inventory
      player.inventory.append(SMALL_POTION)
      player.inventory.append(LARGE_POTION)
      player.inventory.append(MOLDY_BREAD)
      player.inventory.append(RUSTY_DAGGER)
      player.inventory.append(IRON_SWORD)
      player.inventory.append(RAT_CLEAVER)
      player.inventory.append(OLD_KEY)
      player.inventory.append(TORCH)
      player.inventory.append(STRANGE_COIN)

      print("\n=== ITEM INSPECTION TEST ===\n")

      for item in player.inventory:

          print(f"\nInspecting: {item.name}")

          inspect_item(player, item.name)
