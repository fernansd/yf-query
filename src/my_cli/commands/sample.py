import typer
import time
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TaskProgressColumn
from rich.table import Table
from .. import ui

app = typer.Typer()

@app.command()
def hello(name: str = typer.Option("World", "--name", "-n", help="The person to greet")):
    """
    Say hello to someone.
    """
    ui.print_success(f"Hello, [bold magenta]{name}[/bold magenta]!")

@app.command()
def process(items: int = typer.Argument(10, help="Number of items to process")):
    """
    Simulate a long-running process with a progress bar.
    """
    ui.print_info(f"Starting to process {items} items...")
    
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TaskProgressColumn(),
        transient=False,
    ) as progress:
        task = progress.add_task("[cyan]Processing data...", total=items)
        
        for i in range(items):
            time.sleep(0.15)  # Simulate work
            progress.update(task, advance=1)
            
    ui.print_success("Processing complete!")

@app.command()
def info():
    """
    Display a stylized table of system information.
    """
    table = Table(title="Scaffold Information")
    table.add_column("Property", justify="right", style="cyan", no_wrap=True)
    table.add_column("Value", style="magenta")
    
    table.add_row("Package Manager", "uv")
    table.add_row("CLI Router", "Typer")
    table.add_row("UI Framework", "Rich")
    table.add_row("Testing", "pytest")
    
    ui.console.print(table)
