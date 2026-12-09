# RatInTheWalls

A text-based dungeon crawler built in python for COMP 1110 at Thompson Rivers University. 

## About

RatInTheWalls is a turn-based dungeon crawler where you explore rooms, and battle different creatures around the map.

## How to Play

```bash 
python main.py
```

### Commands 

| Command         | Action                          |
|-----------------|---------------------------------|
| `go <direction>`| Move to a connected room        |
| `look`          | Look around the current room    |
| `inventory`     | Show your items                 |
| `take <item>`   | Pick up an item in the room     |
| `attack`        | Fight an enemy in the room      |
| `heal`          | Use a Small Potion to heal      |
| `help`          | Show available commands         |
| `quit`          | Exit the game                   |



## Map

```
                 [Sewers]
                    |
                  north
                    |
               [Main Hall] -------------east---------> [Skeleton Room]
                    |                                         |
                  south                                     south
                    |                                         |
               [Dark Room] --east->[Locked Room] --east->[Mystery Room]                  
```

## Running Tests
```bash 
pytest test_game.py
```
Non-funtional as of now.

## Team 
- Pragyay 
- Francheska 
- Imim
- Marce 