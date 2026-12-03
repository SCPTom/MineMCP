# MineMCP

A Python MCP server for Minecraft Java Edition commands over RCON.

- `main.py` loads `config.env`, logs in to RCON, and starts the MCP server.
- `server.py` contains the `Server` class and registers the MCP tools.
- `minecraft.py` contains the `Minecraft` class that sends Minecraft commands.

## Setup

From the project folder in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Create `config.env` with your RCON settings:

```dotenv
ServerIP=127.0.0.1
ServerPort=25575
RCONPassword=your-rcon-password
```

Start Minecraft with RCON enabled, then start this MCP server:

```powershell
.\.venv\Scripts\python.exe main.py
```

It uses stdio: an MCP client launches this command and communicates through
standard input/output. Running it manually waits for MCP messages.
Use Ctrl+C to stop it. The RCON connection is closed when the server exits.

## Tools

- `setBlock(x, y, z, type)`: set one block.
- `fill(x1, y1, z1, x2, y2, z2, type)`: fill a region, including both corners.

Coordinates are integers; `type` is a block ID such as `minecraft:stone`.
Both tools return Minecraft's command response. Tool calls share one RCON
connection and run one Minecraft command at a time.
