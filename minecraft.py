from mctools import RCONClient
from threading import Lock


class Minecraft:
    def __init__(self, rcon: RCONClient):
        self.rcon = rcon
        self._lock = Lock()

    def setBlock(self, x: int, y: int, z: int, type: str) -> str:
        """Set one block at the given world coordinates. Use a block ID such as minecraft:stone."""
        with self._lock:
            return self.rcon.command(f"setblock {x} {y} {z} {type}")

    def fill(self, x1: int, y1: int, z1: int, x2: int, y2: int, z2: int, type: str) -> str:
        """Fill the inclusive region between two world coordinates with the given block ID."""
        with self._lock:
            return self.rcon.command(f"fill {x1} {y1} {z1} {x2} {y2} {z2} {type}")
