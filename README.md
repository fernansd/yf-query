# Python CLI Scaffold

A modern, fast, and beautiful Python CLI scaffold powered by [Typer](https://typer.tiangolo.com/), [Rich](https://rich.readthedocs.io/), and [uv](https://github.com/astral-sh/uv).

## Features
- **Excellent Developer Experience (DX)**: Uses Python type hints to generate the CLI and options automatically with Typer.
- **Beautiful UI**: Pre-configured with Rich to display gorgeous colors, progress bars, tables, and formatted text.
- **Modern Packaging**: Uses `uv` end-to-end for crazy fast dependency management and environment generation.

## Getting Started

1. Make sure you have `uv` installed (`pip install uv` or `curl -LsSf https://astral.sh/uv/install.sh | sh`).
2. Navigate to this directory:
   ```bash
   cd cli-scaffold
   ```
3. Install and run the tool (Dependencies will be synchronized automatically by `uv`):
   ```bash
   uv run my-cli --help
   ```

## Development

You can run the CLI easily during development:

```bash
uv run my-cli sample info
uv run my-cli sample hello --name Developer
uv run my-cli sample process 15
```

### Running Tests

Tests are written using `pytest`. Run them with:

```bash
uv run pytest
```

### Installing the CLI Globally

You can use `uv tool` to install the CLI to your global environment, making `my-cli` accessible from anywhere:

```bash
uv tool install .
```

To uninstall:
```bash
uv tool uninstall cli-scaffold
```

## Adding New Commands

1. Create a new module in `src/my_cli/commands/` (e.g., `src/my_cli/commands/database.py`).
2. Define a Typer app instance inside it (`app = typer.Typer()`) and add commands.
3. Hook the new sub-app into `src/my_cli/main.py` using `app.add_typer(database.app, name="db")`.

## 🤖 AI-Ready Development

This scaffold is built from the ground up to be easily maintained by AI coding agents (like Cursor, OpenCode, Codex, or Antigravity).

It includes context files that instruct your AI assistant on the exact stack and conventions used:
- **`AGENTS.md`**: The central instruction manual following the emerging Agent Rules specification. Used natively by OpenCode and Codex.
- **`opencode.json`**: An explicit configuration file for OpenCode.
- **`.agents/workflows/`**: Pre-defined workflows (like `test.md`) specifically parseable by **Antigravity**.
- **`.cursorrules`**: Context mappings for AI IDEs like Cursor and Copilot.

When prompting your AI agent, it will automatically consume these files and know to use `uv`, `Typer`, and `Rich` appropriately!

Enjoy building awesome AI-assisted CLIs!
