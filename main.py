import os
from dotenv import load_dotenv
from mctools import RCONClient
from minecraft import Minecraft
from server import Server


load_dotenv(os.path.join(os.path.dirname(__file__), "config.env"))
rcon = RCONClient(os.getenv("ServerIP"), port=int(os.getenv("ServerPort")))

def main():
    try:
        if not rcon.login(os.getenv("RCONPassword")):
            raise RuntimeError("Incorrect RCON password")

        minecraft = Minecraft(rcon)

        server = Server(minecraft)
        server.run()

    finally:
        rcon.stop()


if __name__ == "__main__":
    main()
