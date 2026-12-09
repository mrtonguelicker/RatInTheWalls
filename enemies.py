class Enemy:
    """Base class for all enemies in the game."""

    def __init__(self, name, description, health, attack, defense, loot, ascii_art=""):
        """Create an enemy with stats, loot value, and optional ASCII art."""

        self.name = name
        self.description = description
        self.health = health
        self.max_health = health
        self.attack = attack
        self.defense = defense
        self.loot = loot
        self.ascii_art = ascii_art

    def take_damage(self, damage):
        """Reduce enemy health by the given damage amount."""

        self.health -= damage

    def is_alive(self):
        """Return True if the enemy still has health remaining."""

        return self.health > 0

    def get_info(self):
        """Return a formatted string of the enemy's stats."""

        return (
            f"{self.name}\n"
            f"Health: {self.health}/{self.max_health}\n"
            f"ATK: {self.attack}\n"
            f"DEF: {self.defense}\n"
            f"{self.description}"
        )


class Skeleton(Enemy):
    """A rattling skeleton enemy with low stats."""

    def __init__(self):
        """Create a Skeleton with preset stats."""

        super().__init__(
            name="Skeleton",
            description="A rattling skeleton armed with a rusty sword.",
            health=30,
            attack=8,
            defense=3,
            loot=10,
            ascii_art=r"""
      .-.
     (0.0)
   '=|m|='
     /d\
    // \\
   _|| ||_
"""
        )


class FatRat(Enemy):
    """A giant sewer rat, the weakest enemy."""

    def __init__(self):
        """Create a Fat Rat with preset stats."""

        super().__init__(
            name="Fat Rat",
            description="A giant sewer rat with sharp teeth.",
            health=15,
            attack=4,
            defense=2,
            loot=5,
            ascii_art=r"""
  ,,==.
 //    `
||      ,--~~~~-._ _(\--,_
 \\._,-~   \      '    *  `o
  `---~\( _/,___( /_/`---~~
        ``==-    `==-,
"""
        )


class DarkKnight(Enemy):
    """A knight corrupted by the shadows, a mid tier enemy."""

    def __init__(self):
        """Create a Dark Knight with preset stats."""

        super().__init__(
            name="Dark Knight",
            description="A corrupted knight guarding the throne room.",
            health=40,
            attack=10,
            defense=4,
            loot=30,
            ascii_art=r"""
 _   _   _   _+       |
/_`-'_`-'_`-'_|  \+/  |
\_`M'_`D'_`C'_| _<=>_ |
  `-' `-' `-' 0/ \ / o=o
              \/\ ^ /`0
              | /_^_\
              | || ||
            __|_d|_|b__
"""
        )


class Dragon(Enemy):
    """The final boss of the game."""

    def __init__(self):
        """Create a Dragon with preset stats."""
        
        super().__init__(
            name="Dragon",
            description="The final boss. A massive fire-breathing dragon.",
            health=100,
            attack=15,
            defense=6,
            loot=100,
            ascii_art=r"""
                 ___====-_  _-====___
           _--^^^#####//      \\#####^^^--_
        _-^##########// (    ) \\##########^-_
       -############//  |\^^/|  \\############-
     _/############//   (@::@)   \\############\_
    /#############((     \\//     ))#############\
   -###############\\    (oo)    //###############-
  -#################\\  / VV \  //#################-
 -###################\\/      \//###################-
_#/|##########/\######(   /\   )######/\##########|\#_
|/ |#/\#/\#/\/  \#/\##\  |  |  /##/\#/  \/\#/\#/\#| \|
`  |/  V  V  `   V  \#\| |  | |/#/  V   '  V  V  \|  '
   `   `  `      `   / | |  | | \   '      '  '   '
                    (  | |  | |  )
                   __\ | |  | | /__
                  (vvv(VVV)(VVV)vvv)
"""
        )
