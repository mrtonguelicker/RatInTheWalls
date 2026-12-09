"""Pytests for RatInTheWalls"""

import pytest
from main import Player, parse_command
from combat import calculate_damage
from enemies import Skeleton, FatRat, DarkKnight, Dragon, Enemy
from items import Item, SMALL_POTION, IRON_SWORD, RUSTY_DAGGER
from Room import Room, has_item, check_mystery_answer, create_rooms

# ----------------
# Player Tests

def test_player_init(): 
    """Test that a new player has correct default values."""
    player = Player("Test")
    assert player.name == "Test"
    assert player.health == 100 
    assert player.max_health == 100
    assert player.attack == 10
    assert player.defense == 5
    assert player.inventory == []
    assert player.current_room is None

def test_player_is_alive(): 
    """Test is_alive returns True when the health is above 0."""
    player = Player("Test")
    assert player.is_alive() is True

def test_player_is_dead(): 
    """Test is_alive returns False when health is 0."""
    player = Player("Test")
    player.health = 0
    assert player.is_alive() is False

def test_player_take_damage(): 
        """Test that take damage reduces health correctly."""
        player = Player("Test")
        player.take_damage(30)
        assert player.health == 70
    
def test_player_take_damage_floor(): 
    """Test that health does not go below 0."""
    player = Player("Test")
    player.take_damage(999)
    assert player.health == 0 

def test_player_heal(): 
    """Test that health does not go below 0."""
    player = Player("Test")
    player.take_damage(50)
    player.heal(20)
    assert player.health == 70

def test_player_heal_cap(): 
    """Test that heal does not exceed maximum health."""
    player = Player("Test")
    player.take_damage(10)
    player.heal(999)
    assert player.health == player.max_health
    
def test_player_add_inventory():
    """Test that add_item appends to inventory."""
    player = Player("Test")
    player.inventory.append(SMALL_POTION)
    assert len(player.inventory) == 1
    assert player.inventory[0].name == "Small Potion"

def test_player_str(): 
    """Test the string that represents player."""
    player = Player("Hero")
    assert str(player) == "Hero - HP: 100/100"


#-------------------------
# Parse Commands Test

def test_parse_command_single(): 
    """Test parsing a single word command."""
    action, target = parse_command("look")
    assert action == "look"
    assert target is None

def test_parse_command_with_target():
    """Test parsing with a command and a target."""
    action, target = parse_command("go north")
    assert action == "go"
    assert target == "north"

def test_parse_command_with_multi_word_target():
    """Test parsing command with a multi-word target."""
    action, target = parse_command("take old key")
    assert action == "take"
    assert target == "old key"

def test_parse_command_empty(): 
    """Test parsing command with an empty string."""
    action, target = parse_command("  ")
    assert action is None
    assert target is None

def test_parse_command_case(): 
    """Test that parse_command lowercases input."""
    action, target = parse_command("GO NORTH")
    assert action == "go"
    assert target == "north"


#---------------------------
# Calculate Damage Tests

def test_calculate_damage_minimum(): 
    """Test that damage is always atleast 1."""
    for _ in range(100): 
        dmg = calculate_damage(1, 100)
        assert dmg >= 1
    
def test_calculate_damage_range(): 
    """Test that damage is always within expected range"""
    for _ in range(100): 
        dmg = calculate_damage(20,5)
        assert 12 <= dmg <= 18


#----------------
#Enemy Tests

def test_skeleton_init(): 
    """Test Skeleton has correct stats."""
    s = Skeleton()
    assert s.name == "Skeleton"
    assert s.health == 30 
    assert s.attack == 8
    assert s.defense == 3

def test_fat_rat_init():
    """Test FatRat has correct stats."""
    r = FatRat()
    assert r.name == "Fat Rat"
    assert r.health == 15
    assert r.attack == 4
    assert r.defense == 2

def test_dark_knight_init():
    """Test DarkKnight has correct stats."""
    dk = DarkKnight()
    assert dk.name == "Dark Knight"
    assert dk.health == 40
    assert dk.attack == 10
    assert dk.defense == 4

def test_dragon_init():
    """Test Dragon has correct stats."""
    d = Dragon()
    assert d.name == "Dragon"
    assert d.health == 100
    assert d.attack == 15
    assert d.defense == 6

def test_enemy_take_damage(): 
    """Test that enemy take_damage reduces health."""
    enemy = FatRat()
    enemy.take_damage(5)
    assert enemy.health == 10

def test_enemy_is_alive(): 
    """Test enemy is_alive after taking fatal damage."""
    enemy = FatRat()
    enemy.take_damage(15)
    assert enemy.is_alive() is False


#---------------
#Room Tests

def test_room_init(): 
    """Test Room initializes with correct values."""
    room = Room("Test Room", "A test room.")
    assert room.name == "Test Room"
    assert room.description == "A test room."
    assert room.connections == {}
    assert room.enemy is None
    assert room.item is None

def test_room_connections(): 
    """Test that room connections are set correctly."""
    room1 = Room("Room 1", "First room.")
    room2 = Room("Room 2", "Second room.")
    room1.connections = {"north": room2}
    assert room1.connections["north"] == room2

def test_create_rooms(): 
    """Test that create_rooms returns all six rooms."""
    rooms = create_rooms()
    assert len(rooms) == 6
    assert "entrance" in rooms
    assert "sewers" in rooms
    assert "dark" in rooms
    assert "locked" in rooms
    assert "skeleton" in rooms
    assert "mystery" in rooms

def test_room_default_unlocked(): 
    """Test that rooms are unlocked by default."""
    room = Room("Test", "A test room")
    assert room.unlocked is True

def test_locked_room_state(): 
    """Test that the locked room starts locked"""
    rooms = create_rooms()
    assert rooms["locked"].unlocked is False

#--------------------
#Has Item Tests

def test_has_item_true(): 
    """Test has_item returns True when the player has the item."""
    player = Player("Test")
    player.inventory.append(SMALL_POTION)
    assert has_item(player, "Small Potion") is True

def test_has_item_false(): 
    """Test has_item returns False when the player lacks the item."""
    player = Player("Test")
    assert has_item(player, "Small Potion") is False

def test_has_item_case_insensitive():
    """Test that has_item is case insensitive."""
    player = Player("Test")
    player.inventory.append(SMALL_POTION)
    assert has_item(player, "small potion") is True


#-------------------------
#Mystery Answer Tests

def test_mystery_answer_correct(): 
    """Test correct answer to the riddle."""
    assert check_mystery_answer("star") is True

def test_mystery_answer_case(): 
    """Test that answer check is case insensitive."""
    assert check_mystery_answer("Star") is True
    assert check_mystery_answer("STAR") is True

def test_mystery_answer_wrong(): 
    """Test wrong answer to the riddle."""
    assert check_mystery_answer("moon") is False

def test_mystey_answer_whitespace(): 
    """Test that answer check strips whitespaces."""
    assert check_mystery_answer("  star  ") is True