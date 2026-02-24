# AI Agent Instructions for Python CLI Scaffold

Welcome! You are an AI Coding Agent interacting with the `cli-scaffold` repository. This file serves as your primary context and developer manual. Please adhere strictly to the rules, commands, and conventions outlined below.

## Project Context
This is a modern Python Command Line Interface (CLI) application scaffold. It prioritizes a fast Developer Experience (DX) and a beautiful console User Experience (UX).

The core stack is:
- **[uv](https://docs.astral.sh/uv/)**: Used end-to-end for environment management, dependency resolution, and running applications and tests.
- **[Typer](https://typer.tiangolo.com/)**: Used for CLI routing, argument parsing, and command definition. It relies heavily on Python type hints.
- **[Rich](https://rich.readthedocs.io/)**: Used for all console output formatting, colors, tables, and progress bars.

## Commands Reference

Here are the exact commands you should use when interacting with this project. **Always execute these from the project root (`cli-scaffold/`).**

### Development and Invocation
To run the CLI application during development:
```bash
uv run my-cli [COMMAND] [OPTIONS]
```
For example, to run the sample info command:
```bash
uv run my-cli sample info
```

### Dependency Management
To add a new library to the project:
```bash
uv add <package-name>
```
To add a development dependency:
```bash
uv add --dev <package-name>
```

### Testing
To run the test suite using pytest:
```bash
uv run pytest
```

## Coding Conventions

When modifying or adding code to this repository, you must follow these rules:

1. **UV Only:** Never use `pip`, `poetry`, or `virtualenv` directly. All Python execution and package management MUST be done through `uv`.
2. **Type Hints are Mandatory:** Because we use Typer, you MUST provide accurate Python type hints for all function arguments and return types. Typer uses these to generate the CLI interface.
3. **No Raw Prints:** Do not use the standard Python `print()` function. For any console output, use the helper functions defined in `src/my_cli/ui.py` (e.g., `ui.print_success()`, `ui.print_error()`) or use Rich directly.
4. **Modularity:** When adding new commands, create a new sub-module in `src/my_cli/commands/` rather than cluttering `main.py`. Instantiate a specific `app = typer.Typer()` for that module and hook it into the main app via `add_typer()`.
5. **Testing:** Write tests using `pytest` and Typer's `CliRunner` for any new command logic. Store tests in the `tests/` directory.

By following these guidelines, you will ensure a consistent and high-quality codebase. Happy coding!
