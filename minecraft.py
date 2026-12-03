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

    def getPlayerPosition(self, player: str) -> str:
        """Get the world coordinates of a player."""
        with self._lock:
            return self.rcon.command(f"data get entity {player} Pos")

    def buildSphere(self, center_x: int, center_y: int, center_z: int, radius: int, block_type: str) -> None:
        """Build a sphere of the given block type at the specified center coordinates."""
        with self._lock:
            for x in range(center_x - radius, center_x + radius + 1):
                for y in range(center_y - radius, center_y + radius + 1):
                    for z in range(center_z - radius, center_z + radius + 1):
                        if (x - center_x) ** 2 + (y - center_y) ** 2 + (z - center_z) ** 2 <= radius ** 2:
                            self.setBlock(x, y, z, block_type)

    def whoIsOnline(self) -> str:
        """Get a list of online players."""
        with self._lock:
            return self.rcon.command("list")

