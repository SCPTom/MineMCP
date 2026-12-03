import os
from dotenv import load_dotenv
from mctools import RCONClient


load_dotenv(os.path.join(os.path.dirname(__file__), "config.env"))
rcon = RCONClient(os.getenv("ServerIP"), port=int(os.getenv("ServerPort")))

def main():
    try:
        if not rcon.login(os.getenv("RCONPassword")):
            raise RuntimeError("Incorrect RCON password")

        print(rcon.command("say RCON working or some shit"))
        rcon.command("fill 2 84 33 5 84 39 minecraft:redstone_wire")

    finally:
        rcon.stop()


if __name__ == "__main__":
    main()
