# Microsoft Foundry Agent Client

A minimal Python script that connects to an existing agent hosted in
**Microsoft Foundry** (Azure AI Foundry) and sends it a message from the command line.

The agent used here is **`computing-historian`**. It answers questions about the history of
computing and artificial intelligence: people, events and vintage computers. The agent itself
is created and configured in the Foundry portal. This repo only contains the client code that
calls it.

## How it works

1. `agent.py` loads connection settings from a `.env` file.
2. It authenticates to Azure with `DefaultAzureCredential`.
3. It connects to the named, versioned agent in your Foundry project.
4. It sends a prompt and prints the agent's reply.

## Tech stack

| Component | Purpose |
| --- | --- |
| Python 3.11+ | Runtime |
| [`agent-framework-foundry`](https://pypi.org/project/agent-framework-foundry/) | `FoundryAgent` client from Microsoft Agent Framework |
| [`azure-identity`](https://pypi.org/project/azure-identity/) | `DefaultAzureCredential` for Azure authentication |
| [`python-dotenv`](https://pypi.org/project/python-dotenv/) | Loads settings from `.env` |
| Azure CLI | Provides the local sign-in that `DefaultAzureCredential` uses |

## Prerequisites

- Python 3.11 or newer
- An Azure subscription with a **Microsoft Foundry project** and a deployed agent
- Your Azure account must have access to the Foundry project, for example the
  **Azure AI User** role on the project
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli)

## Setup

### 1. Clone and install dependencies

```bash
git clone <your-repo-url>
cd ms-foundry-agent

python -m venv .venv
# Windows (PowerShell):  .venv\Scripts\Activate.ps1
# Windows (Git Bash):    source .venv/Scripts/activate
# macOS / Linux:         source .venv/bin/activate

pip install -r requirements.txt
```

### 2. Configure environment variables

Copy the example file and fill in your values:

```bash
cp .env.example .env
```

| Variable | Description | Example |
| --- | --- | --- |
| `FOUNDRY_PROJECT_ENDPOINT` | Project endpoint, shown on the project overview page in the Foundry portal | `https://<resource>.services.ai.azure.com/api/projects/<project>` |
| `FOUNDRY_AGENT_NAME` | Name of the agent | `computing-historian` |
| `FOUNDRY_AGENT_VERSION` | Agent version to call | `1` |

### 3. Sign in to Azure

```bash
az login --tenant <YOUR_TENANT_ID>
az account show   # confirm the right tenant and subscription
```

Pass `--tenant` explicitly. See [Troubleshooting](#troubleshooting) for why.

## Run

```bash
python agent.py
```

Example output:

```
Hello! I specialize in the history of computing and artificial intelligence. ...
```

To ask something different, edit the prompt string passed to `agent.run(...)` in `agent.py`.

## Project structure

```
.
├── agent.py          # Main script: connects to the Foundry agent and sends a message
├── requirements.txt  # Python dependencies
├── .env.example      # Template for required environment variables
├── .env              # Your local settings (not committed)
└── README.md
```

## Troubleshooting

**`KeyError: 'FOUNDRY_PROJECT_ENDPOINT'`**
The `.env` file is missing, is in the wrong folder, or doesn't contain the variable.
It must sit next to `agent.py`, and the script must call `load_dotenv()`.

**`Azure CLI not found on path` / `az: command not found`**
Install the Azure CLI, then fully restart your editor or terminal. Terminals inherit the PATH
from when the app started, so a new tab is not enough. On Windows with Git Bash you can also run:
`export PATH="$PATH:/c/Program Files/Microsoft SDKs/Azure/CLI2/wbin"`

**`AADSTS50076` (multi-factor authentication required) / "No subscriptions found"**
A plain `az login` can fail on MFA-protected tenants, which makes the CLI list no subscriptions.
Log in to the specific tenant instead:

```bash
az login --tenant <TENANT_ID>
# or, if no browser is available:
az login --tenant <TENANT_ID> --use-device-code
```

**`DefaultAzureCredential failed to retrieve a token`**
No usable credential was found. Run `az login` as above, or set `AZURE_TENANT_ID`,
`AZURE_CLIENT_ID` and `AZURE_CLIENT_SECRET` for a service principal.

**401 / 403 when calling the agent**
You are signed in but lack permission. Ask for a role such as **Azure AI User** on the Foundry project.

## Security notes

- Never commit `.env` or any secrets. `.env` is listed in `.gitignore`.
- No API keys are used. Authentication goes through your Azure identity.
- For CI or production, use a managed identity or service principal instead of `az login`.
  `DefaultAzureCredential` picks these up automatically.
