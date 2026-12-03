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
