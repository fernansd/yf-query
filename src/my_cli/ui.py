"""
UI helpers utilizing the Rich package for consistent CLI styling.
"""

from rich.console import Console
from rich.panel import Panel
from rich.text import Text

# Initialize a global console
console = Console()

def print_success(message: str) -> None:
    """Prints a styled success message."""
    text = Text(f"✔ {message}", style="bold green")
    console.print(text)

def print_error(message: str) -> None:
    """Prints a styled error message."""
    text = Text(f"✖ {message}", style="bold red")
    console.print(text)

def print_warning(message: str) -> None:
    """Prints a styled warning message."""
    text = Text(f"⚠ {message}", style="bold yellow")
    console.print(text)

def print_info(message: str) -> None:
    """Prints an informational message."""
    text = Text(f"ℹ {message}", style="bold blue")
    console.print(text)

def show_panel(message: str, title: str = "Info") -> None:
    """Displays a styled panel."""
    panel = Panel(message, title=title, border_style="cyan")
    console.print(panel)
