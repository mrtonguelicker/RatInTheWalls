Treasure room
"""PLayers enter to room to find 1 of 3 chest to find the golden key to exit the room"""

def is_valide_chest(choice):
  """Check whether the player's choice is valid."""
  return choice in ["1", "2", "3"]

def check_chest(choice):
  """Check whether the player's selected choice has the golden key"""
  if choice == "3":
    return = "golden key"
  else:
    return = "Sorry, this chest is empty please try again"
