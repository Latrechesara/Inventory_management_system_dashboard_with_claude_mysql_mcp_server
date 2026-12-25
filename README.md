# Inventory Management System Dashboard (MySQL + Custom MCP Server + Claude)

A Python-based Model Context Protocol (MCP) server that connects a MySQL inventory database to Claude for conversational querying, data analysis, and interactive Inventory Stock Dashboard generation.

## Overview

<img width="1906" height="1006" alt="inventory_management_system" src="https://github.com/user-attachments/assets/5311d0e7-d66c-41ce-9e3c-18237aec95aa" />




This project enables Claude to inspect live inventory data from MySQL via a custom MCP server and render an interactive **Inventory Stock Dashboard** artifact with:

* Summary KPI cards (Total units on hand, total items, average units per item, low-stock items).
* Dynamic filtering by **Location** (e.g., Algiers, Oran, Constantine, Annaba, WarehouseA), **Category** (e.g., Laptops, Mobiles, Tablets, Accessories), and **Low stock threshold**.
* Visual breakdowns including **Units by category** (donut chart), **Units by location** (horizontal bars), **Category by location** matrix, low-stock alerts, and searchable item tables.
* Export options (HTML, Markdown, Print/PDF) from the dashboard view.

## Repository Structure

```text
Inventory_management_system_dashboard_with_claude_mysql_mcp_server/
├── README.md
├── db_inventory.sql            # Database schema and seed data
├── inventory_mcp_server.py     # Custom Python MCP server for MySQL
├── pyproject.toml              # Project metadata and dependencies
├── test.py                     # General / database connectivity tests
├── test_mcp.py                 # MCP server tests
└── uv.lock                     # Locked dependency versions (uv)
```

## Prerequisites

* **Python** (compatible with `pyproject.toml`)
* **uv** (recommended for managing dependencies and `uv.lock`)
* **MySQL Server** (running locally or remotely)
* **Claude** (client with MCP server support)

## Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Latrechesara/Inventory_management_system_dashboard_with_claude_mysql_mcp_server.git
cd Inventory_management_system_dashboard_with_claude_mysql_mcp_server
```

### 2. Install Dependencies

Using `uv`:

```bash
uv sync
```

### 3. Initialize the MySQL Database

Import `db_inventory.sql` into your MySQL instance:

```bash
mysql -u <your_username> -p < db_inventory.sql
```

### 4. Configure Environment / Database Connection

Set your MySQL connection details (host, port, user, password, database name) according to how `inventory_mcp_server.py` reads configuration (environment variables or config values).

## Connecting to Claude (MCP Configuration)

Add the server to your Claude MCP configuration pointing to `inventory_mcp_server.py` via `uv`:

```json
{
  "mcpServers": {
    "inventory-mysql": {
      "command": "uv",
      "args": [
        "--directory",
        "/path/to/Inventory_management_system_dashboard_with_claude_mysql_mcp_server",
        "run",
        "inventory_mcp_server.py"
      ]
    }
  }
}
```

## Usage

1. Start/restart Claude so it loads the `inventory-mysql` MCP server.
2. Ask Claude to query your inventory, for example:
   * *"List all inventory and summarize total units."*
   * *"Do the data analysis on this data and create a dashboard for it."*
3. Interact with the generated **Inventory Stock Dashboard** using the Location, Category, and Low-stock threshold controls, or export the view as HTML, Markdown, or PDF.

## Testing

Run the included test scripts to verify database access and MCP behavior:

```bash
uv run python test.py
uv run python test_mcp.py
```

## Notes & Data Quality

* Ensure product records include consistent `Location` and `Category` values so aggregations and percentages in the dashboard remain accurate.
* Avoid exposing production MySQL credentials in source control; use environment variables or a local `.env` file excluded by `.gitignore`.
