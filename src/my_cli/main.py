import typer
from .commands import sample
from . import ui

app = typer.Typer(
    name="my-cli",
    help="A beautiful and powerful Python CLI scaffold.",
    add_completion=False,
)

# Add subcommands
app.add_typer(sample.app, name="sample", help="Sample commands to demonstrate functionality.")

@app.callback(invoke_without_command=True)
def main(
    ctx: typer.Context,
    version: bool = typer.Option(
        False,
        "--version",
        "-v",
        help="Show the application version and exit.",
    ),
):
    """
    My Awesome CLI Tool Scaffold
    """
    if version:
        ui.print_info("my-cli version 0.1.0")
        raise typer.Exit()
        
    if ctx.invoked_subcommand is None:
        ui.show_panel("Welcome to My CLI Tool!\nUse [bold cyan]--help[/bold cyan] for more information.", title="Welcome")

if __name__ == "__main__":
    app()
