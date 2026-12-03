"""
Room.py

Handles:
- Room creation
- Room descriptions
- Room connections
- Enemies and Items
- Room challenges
"""

from items import TORCH, OLD_KEY, STRANG_COIN
from enemies import Skeleton

class Room:
  """Represent a room that the player can explore."""
  def __init__(self, name, description, connection=None, enemy=None, item=None, is_shop=False,):

    """Create a room with its own information and features."""
    self.name = name
    self.description = description
    self.connections = connections if connections is not None else {}
    self.enemy = enemy
    self.item = item
    self.is_shop = is_shop

#GENERAL ROOM FUNCTION
#---------------------------------------------------

def dark_room(player):
  """Check whether the player has a torch to see the exit."""
  if has_item(player, TORCH.name):
    return "You use your Torch and find the exit!"

  return "It is too dark! You need a Torch to fing the exit."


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

