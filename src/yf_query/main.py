import time
import typer
from rich.table import Table
from . import ui
from .fetcher import fetch_and_store
from .db import get_session, StockData, init_db

app = typer.Typer(
    name="yf-query",
    help="A CLI to query Yahoo Finance and store data locally.",
    add_completion=False,
    context_settings={"help_option_names": ["-h", "--help"]},
)

@app.command()
def fetch(
    ticker: str = typer.Argument(..., help="The stock ticker symbol (e.g. AAPL)"),
    window: str = typer.Option("1d", "--window", "-w", help="Time period to fetch (e.g. 1d, 5d, 1mo)"),
    frequency: str = typer.Option("1h", "--frequency", "-f", help="Data interval (e.g. 1m, 1h, 1d)")
):
    """Fetch data for a ticker once and store it in the database."""
    ui.print_info(f"Starting single fetch for {ticker}...")
    fetch_and_store(ticker, window, frequency)

@app.command()
def service(
    ticker: str = typer.Argument(..., help="The stock ticker symbol (e.g. AAPL)"),
    window: str = typer.Option("1d", "--window", "-w", help="Time period to fetch (e.g. 1d, 5d, 1mo)"),
    frequency: str = typer.Option("1h", "--frequency", "-f", help="Data interval (e.g. 1m, 1h, 1d)"),
    interval_seconds: int = typer.Option(60, "--interval-seconds", "-i", help="Seconds to wait between background fetches")
):
    """Run a service to periodically fetch and update data for a ticker."""
    ui.print_info(f"Starting background service for {ticker}. Fetching every {interval_seconds} seconds.")
    try:
        while True:
            fetch_and_store(ticker, window, frequency)
            ui.print_info(f"Waiting {interval_seconds} seconds for next fetch...")
            time.sleep(interval_seconds)
    except KeyboardInterrupt:
        ui.print_info("\nService stopped by user.")

@app.command()
def history(
    ticker: str = typer.Argument(..., help="The stock ticker symbol to view"),
    limit: int = typer.Option(20, "--limit", "-l", help="Number of records to show")
):
    """View saved historical data for a ticker."""
    session = get_session()
    records = session.query(StockData).filter_by(ticker=ticker).order_by(StockData.timestamp.desc()).limit(limit).all()
    
    if not records:
        ui.print_warning(f"No records found for {ticker}.")
        return
        
    table = Table(title=f"Recent History for {ticker}")
    table.add_column("Timestamp", style="cyan")
    table.add_column("Open", style="magenta")
    table.add_column("High", style="magenta")
    table.add_column("Low", style="magenta")
    table.add_column("Close", style="green")
    table.add_column("Volume", style="yellow")
    
    for r in records:
        table.add_row(
            str(r.timestamp),
            f"{r.open_price:.2f}" if r.open_price is not None else "N/A",
            f"{r.high_price:.2f}" if r.high_price is not None else "N/A",
            f"{r.low_price:.2f}" if r.low_price is not None else "N/A",
            f"{r.close_price:.2f}" if r.close_price is not None else "N/A",
            f"{r.volume:,.0f}" if r.volume else "0"
        )
        
    ui.console.print(table)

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
    Yahoo Finance Data CLI Tool
    """
    # Always make sure DB is initialized
    init_db()
    
    if version:
        ui.print_info("yf-query version 0.1.0")
        raise typer.Exit()
        
    if ctx.invoked_subcommand is None:
        ui.show_panel("Welcome to yf-query!\nUse [bold cyan]-h[/bold cyan] or [bold cyan]--help[/bold cyan] for more information.", title="Welcome")

if __name__ == "__main__":
    app()
