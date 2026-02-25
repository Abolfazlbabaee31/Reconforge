from rich.console import Console
from rich.table import Table

console = Console()

def print_section(title):
    console.print(f"\n[bold cyan]=== {title} ===[/bold cyan]")

def print_dict(data: dict):
    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("Key")
    table.add_column("Value")

    for key, value in data.items():
        table.add_row(str(key), str(value))

    console.print(table)
