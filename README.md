<p align="center">
  <img src="images/logo.png" alt="MineMCP — lightweight MCP for Minecraft" width="760">
</p>

# MineMCP

A lightweight Python server that connects AI assistants to **Minecraft Java Edition** through the Model Context Protocol (MCP). Place blocks, fill regions, locate players and see who's online from your AI client's chat.

MineMCP translates tool calls into Minecraft commands using **RCON**, Minecraft's remote console. It runs locally over **stdio**, so your MCP client starts the Python process and communicates through standard input and output.

**How it connects:** Codex, Claude or Antigravity → MineMCP → RCON → your Minecraft server.

## Requirements

- Python 3.11 or later. Development has been checked with Python 3.14.
- Git to clone this repository.
- A running Minecraft Java Edition server with RCON enabled, and permission to administer it.
- An MCP client: Codex, Claude Code, Claude Desktop or Google Antigravity.
- The Java runtime required by your Minecraft server version.

The examples below use **Windows and PowerShell**. On macOS or Linux, use `python3` when creating the virtual environment and `.venv/bin/python` in place of `.venv\Scripts\python.exe`.

## Install MineMCP

### 1. Clone the repository and install the dependencies

```powershell
git clone https://github.com/SCPTom/MineMCP.git
cd MineMCP
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

The dependencies are installed in the project's virtual environment. You do not need to activate it when using the commands in this guide.

### 2. Enable RCON on your Minecraft server

Stop the Minecraft server, then update these entries in its `server.properties` file:

```properties
enable-rcon=true
rcon.port=25575
rcon.password=replace-with-a-strong-password
```

Restart the Minecraft server to apply the settings. MineMCP connects to the **RCON port**, which is usually `25575`; the Minecraft game port is usually `25565`.

### 3. Create your connection settings

Create a file named **`config.env`** beside the main script:

```dotenv
ServerIP=127.0.0.1
ServerPort=25575
RCONPassword=replace-with-a-strong-password
```

Match the password and port to your Minecraft server's RCON settings. Use `127.0.0.1` when both programs run on the same computer, or the Minecraft server's reachable address when it runs elsewhere. Keep the variable names exactly as shown.

`config.env` is ignored by Git. Keep passwords out of commits. RCON is unencrypted: keep it on your own computer or a trusted private network, or use an encrypted tunnel for remote access.

### 4. Find the launch paths

From the project folder, run:

```powershell
(Resolve-Path .\.venv\Scripts\python.exe).Path
(Resolve-Path .\main.py).Path
```

Use these two absolute paths when configuring your MCP client. In the examples below, **replace `C:\path\to\MineMCP` with your actual project folder**.

Keep the Minecraft server running. Your AI client launches MineMCP itself; you do not need to leave a separate Python terminal running.

## Connect to Codex

### Using the CLI

If the `codex` command is available in your terminal, run:

```powershell
codex mcp add minecraft -- "C:\path\to\MineMCP\.venv\Scripts\python.exe" "C:\path\to\MineMCP\main.py"
codex mcp list
```

### Using the configuration file

If your terminal reports that `codex` is not recognised, add this entry to **`%USERPROFILE%\.codex\config.toml`** instead:

```toml
[mcp_servers.minecraft]
command = 'C:\path\to\MineMCP\.venv\Scripts\python.exe'
args = ['C:\path\to\MineMCP\main.py']
```

Use either the CLI or the file method. If a `minecraft` entry already exists, update it rather than adding another table with the same name. Preserve your other server entries.

Restart Codex after saving. Check the MCP server list and ask it to list the players online to confirm the connection.

See the [official Codex MCP guide](https://learn.chatgpt.com/docs/extend/mcp?surface=cli) for client configuration options.

## Connect to Claude

### Claude Code

With Claude Code installed and its `claude` command available, register MineMCP for your user account:

```powershell
claude mcp add --transport stdio --scope user minecraft -- "C:\path\to\MineMCP\.venv\Scripts\python.exe" "C:\path\to\MineMCP\main.py"
claude mcp get minecraft
```

Open Claude Code and use **`/mcp`** to check the server's status. Review any approval prompts, then ask which players are online.

See the [official Claude Code MCP guide](https://code.claude.com/docs/en/mcp).

### Claude Desktop

1. Open **Settings → Developer → Edit Config**.
2. Add the following `minecraft` entry under `mcpServers` in `claude_desktop_config.json`. On Windows, the file is at `%APPDATA%\Claude\claude_desktop_config.json`.
3. Save the file, fully quit Claude Desktop and reopen it.

```json
{
  "mcpServers": {
    "minecraft": {
      "command": "C:\\path\\to\\MineMCP\\.venv\\Scripts\\python.exe",
      "args": ["C:\\path\\to\\MineMCP\\main.py"]
    }
  }
}
```

If you already have other servers configured, merge the `minecraft` entry into the existing `mcpServers` object. JSON paths require doubled backslashes, as shown above.

Check that MineMCP's tools are available, then ask who's online. This guide configures the local Desktop app; MineMCP does not currently expose an HTTP endpoint for a web connector.

See the [official guide to connecting local MCP servers](https://modelcontextprotocol.io/docs/develop/connect-local-servers).

## Connect to Google Antigravity

In the Antigravity IDE:

1. Open **…** at the top of the agent side panel and select **MCP Servers**.
2. Select **Manage MCP Servers → View raw config**.
3. Add the following entry to the `mcpServers` object in `mcp_config.json`, preserving any existing servers.

```json
{
  "mcpServers": {
    "minecraft": {
      "command": "C:\\path\\to\\MineMCP\\.venv\\Scripts\\python.exe",
      "args": ["C:\\path\\to\\MineMCP\\main.py"]
    }
  }
}
```

Save the configuration, then reload the MCP server list or restart Antigravity. Check that the server connects and its tools appear, then ask which players are online.

Use the raw configuration opened by your installed version so you edit the correct file. The current guide lists global configuration at `~/.gemini/config/mcp_config.json` and workspace configuration at `.agents/mcp_config.json`.

See the [official Google Antigravity MCP guide](https://antigravity.google/docs/mcp).

## Available commands

These are the tool names registered with MCP. Coordinates and radius values are integers. Block types are Minecraft block IDs, such as `minecraft:stone` or `minecraft:glass`.

| Tool | Arguments | What it does |
| --- | --- | --- |
| `setBlock` | `x`, `y`, `z`, `type` | Places or replaces one block at the specified coordinates. Returns the Minecraft command response. |
| `fill` | `x1`, `y1`, `z1`, `x2`, `y2`, `z2`, `type` | Fills the region between two corners, including both corners. Returns the Minecraft command response. |
| `getPlayerPosition` | `player` | Gets an online player's coordinates using their Minecraft username. Returns the server's text response. |
| `whoIsOnline` | None | Returns the online player count and names. |
| `buildSphere` | `center_x`, `center_y`, `center_z`, `radius`, `block_type` | Intended to build a solid sphere. Currently affected by the locking issue described below. |

Building tools use absolute coordinates and the server command context. There is currently no dimension argument. Minecraft's normal command restrictions, including loaded chunks and fill limits, still apply.

### Example requests

Once your client is connected, try:

- "Who's online on the Minecraft server?"
- "Get the position of player Alex."
- "Place a glass block at x=10, y=80, z=10."
- "Fill the area from 10, 79, 10 to 20, 79, 20 with stone."

Replace `Alex` with an online player's actual username. Building commands change the world immediately; inspect the coordinates before approving a call.

### Current limitation: sphere building

`buildSphere` is exposed as a tool, but currently hangs for a non-negative radius: it holds a non-reentrant lock and calls `setBlock`, which tries to acquire that same lock again. Avoid using this tool until the nested locking is corrected. It also has no radius validation or progress reporting yet.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| `int()` reports a `NoneType` value | Confirm that `config.env` exists beside the main script and contains `ServerPort`. |
| Connection refused or timed out | Start the Minecraft server, enable RCON, check the address and RCON port, and check any firewall rules between the two programs. |
| Incorrect RCON password | Match `RCONPassword` to `rcon.password`, then restart the Minecraft server if you changed its properties. |
| `ModuleNotFoundError` | Configure the client to use the project's virtual-environment Python and install `requirements.txt` with that interpreter. |
| The Python terminal appears to wait without doing anything | Stdio is waiting for MCP messages. Configure the AI client to launch MineMCP. |
| Tools do not appear in the client | Check the absolute paths, restart or reload the client's MCP connection, and inspect its connection logs. |
| A command returns a Minecraft error | Check the block ID, coordinates, player name and whether the relevant chunks are loaded. |
| A sphere call never finishes | See the known locking issue above. Restart the MCP process to recover. |

To check startup manually from the project folder:

```powershell
.\.venv\Scripts\python.exe main.py
```

With a successful RCON login, the process waits for MCP requests. This alone does not confirm that an AI client is connected. Press **Ctrl+C** to exit.

## Project structure

```text
MineMCP/
├── images/
│   └── logo.png       # README logo
├── main.py            # Loads settings, logs in to RCON and starts MCP
├── server.py          # Server class and MCP tool registration
├── minecraft.py       # Minecraft class and RCON commands
├── requirements.txt   # Python dependencies
├── config.env         # Local RCON settings; ignored by Git
└── README.md
```
