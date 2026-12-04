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
from enemies import Skeleton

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

#GENERAL ROOM FUNCTION
#---------------------------------------------------

def has_item(player, item_name):
    """Check wether the player has a specific item."""
  
    for item in player.inventory:
        if item.name.lower() == item_name.lower():
            return True
    return False


#DARK ROOM
#-----------------------------------------------------

def dark_room(player):
    """Check whether the player has a torch to see the exit."""
      
    if has_item(player, TORCH.name):
         return "You use your Torch and find the exit!"
      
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
    """Reveal a puzzle clude if the player has the Strange Coin."""
    if has_item(player, STRANGE_COIN.name):
        return "The Strange Coin reveals a clue: the correct symbol is the star."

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
    dark = Room(
      name="Dark Room",
      description="A dark room where you can barely see anything.",
    )
  
    locked = Room(
      name="Locked Room", 
      description="A room with a locked door blocking the exit.",
    )

    skeleton = Room(
      name="Skeleton Room",
      description="A skeleton is guarding the passage.",
      enemy=Skeleton(),
    )

    mystery = Room(
      name="Mystery Room",
      description="Three mysterious symbols are carved into the wall.",
    )

    #Connect the rooms.
    dark.connections = {
        "east": locked,
    }

    locked.connections = {
        "west": dark,
        "south": skeleton,
    }

    skeleton.connections = {
        "north": locked,
        "east": mystery,
    }

    mystery.connections = {
        "west": skeleton,
    }

    #Put all rooms into a dictionary
    rooms = {
        "dark": dark,
        "locked": locked,
        "skeleton": skeleton,
        "mystery": mystery,
    }

    return rooms
