# enemies.py

class Enemy:
    def __init__(self, name, description, health, attack, defense, loot, ascii_art=""):
        self.name = name
        self.description = description
        self.health = health
        self.max_health = health
        self.attack = attack
        self.defense = defense
        self.loot = loot
        self.ascii_art = ascii_art

    def take_damage(self, damage):
        self.health -= damage

    def is_alive(self):
        return self.health > 0

    def get_info(self):
        return (
            f"{self.name}\n"
            f"Health: {self.health}/{self.max_health}\n"
            f"ATK: {self.attack}\n"
            f"DEF: {self.defense}\n"
            f"{self.description}"
        )


class Skeleton(Enemy):
    def __init__(self):
        super().__init__(
            name="Skeleton",
            description="A rattling skeleton armed with a rusty sword.",
            health=30,
            attack=8,
            defense=2,
            loot=10,
            ascii_art=r"""
   .-.
  (o o)
  | O \
   \   \
    `~~~'
"""
        )


class FatRat(Enemy):
    def __init__(self):
        super().__init__(
            name="Fat Rat",
            description="A giant sewer rat with sharp teeth.",
            health=20,
            attack=5,
            defense=1,
            loot=5,
            ascii_art=r"""
  (\__/)
  (='.'=)
  (")_(")
"""
        )


class DarkKnight(Enemy):
    def __init__(self):
        super().__init__(
            name="Dark Knight",
            description="A corrupted knight guarding the throne room.",
            health=60,
            attack=12,
            defense=5,
            loot=30,
            ascii_art=r"""
    /\
   ||||
   ||||
  /____\
   |  |
   |__|
"""
        )


class Dragon(Enemy):
    def __init__(self):
        super().__init__(
            name="Dragon",
            description="The final boss. A massive fire-breathing dragon.",
            health=120,
            attack=20,
            defense=8,
            loot=100,
            ascii_art=r"""
              / \__
     (    @\___
      /         O
     /   (_____/
    /_____/   U
"""
        )
