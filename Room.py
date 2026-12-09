"""
Room.py

Handles:
- Room creation
- Room descriptions
- Room connections
- Enemies and Items
- Room challenges
"""

from items import TORCH, OLD_KEY, STRANGE_COIN
from enemies import Skeleton, FatRat, DarkKnight, Dragon

class Room:
    """Represent a room that the player can explore."""
    def __init__(self, name, description, connections=None,
                 enemy=None, item=None, is_shop=False):
        """Create a room with its own information and features."""
                     
        self.name = name
        self.description = description
        self.connections = connections if connections is not None else {}
        self.enemy = enemy
        self.item = item
        self.is_shop = is_shop
        self.unlocked = True

    def __str__(self):
        """Return the room name and description."""
        return f"\n--- {self.name} ---"

#GENERAL ROOM FUNCTION
#---------------------------------------------------

def has_item(player, item_name):
    """Check whether the player has a specific item."""
  
    for item in player.inventory:
        if item.name.lower() == item_name.lower():
            return True
    return False


#DARK ROOM
#-----------------------------------------------------

def dark_room(player):
    """Check whether the player has a torch to see the exit."""
      
    if has_item(player, TORCH.name):
        return "You use your Torch to see what's hiding in the dark."
      
    return "It is too dark! You need a Torch to find the exit."


#LOCKED ROOM
#---------------------------------------------------

def locked_room(player):
    """Check whether the player has an Old Key to unlock the door."""
    if has_item(player, OLD_KEY.name):
        return "You use the Old Key. The door unlocks!"

    return "The door is locked. You need an Old Key to unlock the door."


#SKELETON ROOM
#----------------------------------------------------

def skeleton_room():
    """Create a Skeleton enemy for the player to fight."""
    return Skeleton()


#MYSTERY ROOM
#----------------------------------------------------

def mystery_room(player):
    """Reveal a puzzle clue if the player has the Strange Coin."""
    if has_item(player, STRANGE_COIN.name):
        return "The Strange Coin reveals a clue: Look to the sky when the sun falls and watch thousands take its place."

    return "The symbols are mysteries. You need the Strange Coin for a clue."

def check_mystery_answer(answer):
    """Check whether the player's puzzle answer is correct."""
    return answer.lower().strip() == "star"


#-----------------------------------------------------
#CREATE AND CONNECT ROOMS
#-----------------------------------------------------

def create_rooms():
    """Create four rooms and connect their Room objects."""

    #Create the rooms
    entrance = Room(
        name="Main Hall",
        description="A dimly lit hall.",
    )

    sewers = Room(
        name="Sewers",
        description="A damp tunnel. You sense another presence in the dark.",
        enemy=FatRat(),
        item=TORCH
    )

    dark = Room(
      name="Dark Room",
      description="A dark room where you can barely see anything.",
      enemy=DarkKnight(),
      item=OLD_KEY
    )
  
    locked = Room(
      name="Locked Room", 
      description="A room with a locked door blocking the exit. Scratching sounds come from the corners.",
      enemy=FatRat(),
    )
    locked.unlocked = False

    skeleton = Room(
      name="Skeleton Room",
      description="Bones litter the floor. Something stands in the shadows.",
      enemy=Skeleton(),
      item=STRANGE_COIN
    )

    mystery = Room(
      name="Mystery Room",
      description="You see an intimidating figure guarding three mysterious symbols that are carved into the wall.", 
      enemy=Dragon()
    )

    #Connect the rooms
    entrance.connections = {"north": sewers, "south": dark, "east": skeleton}
    sewers.connections = {"south": entrance}
    dark.connections = {"north": entrance, "east": locked}
    locked.connections = {"west": dark, "east": mystery}
    skeleton.connections = {"west": entrance, "south": mystery}
    mystery.connections = {"west": locked, "north": skeleton}

    #Put all rooms into a dictionary
    rooms = {
        "entrance": entrance,
        "sewers": sewers,
        "dark": dark,
        "locked": locked,
        "skeleton": skeleton,
        "mystery": mystery,
    }

    return rooms