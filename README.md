# Taiwan FactCheck MCP Server (mcp-tw-factcheck)

A Model Context Protocol (MCP) server that provides access to the **Taiwan FactCheck Center (台灣事實查核中心)**.
It allows LLMs to search for debunked rumors and retrieve the latest fact-check reports to combat misinformation.

## 🇹🇼 Features
- **Search Fact-Checks**: Search for specific rumors (e.g., "地震", "疫苗", "詐騙").
- **Latest Reports**: Get the most recent fact-check articles.
- **Source**: Directly fetches data from [tfc-taiwan.org.tw](https://tfc-taiwan.org.tw).

## 🛠 Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/simonliu-moltbot/mcp-tw-factcheck.git
    cd mcp-tw-factcheck
    ```

2.  **Create a virtual environment**:
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## ⚙️ Configuration

### Claude Desktop
Add this to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "tw-factcheck": {
      "command": "/absolute/path/to/mcp-tw-factcheck/.venv/bin/python",
      "args": ["/absolute/path/to/mcp-tw-factcheck/src/server.py"]
    }
  }
}
```

### Dive (Mcp-Get)
- **Type**: `stdio`
- **Command**: `/absolute/path/to/mcp-tw-factcheck/.venv/bin/python`
- **Args**: `/absolute/path/to/mcp-tw-factcheck/src/server.py`

## 🧩 Tools

### `search_factcheck`
Search for rumors or fact-check reports.
- **Input**: `query` (string) - e.g., "地震"
- **Output**: List of matching reports with title, summary, and link.

### `get_latest_factchecks`
Get the latest fact-check reports.
- **Input**: None
- **Output**: List of recent reports.

## ⚠️ Disclaimer
This project is an unofficial tool and is not affiliated with the Taiwan FactCheck Center. Data is retrieved from their public website. Please respect their terms of service.
