from rich.console import Console
from rich.table import Table
from rich.spinner import Spinner
from rich.progress import Progress, SpinnerColumn, TextColumn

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

def run_with_spinner(task_name, func, *args, **kwargs):
    with Progress(SpinnerColumn(), TextColumn("[progress.description]{task.description}")) as progress:
        task = progress.add_task(task_name, start=False)
        progress.start_task(task)
        result = func(*args, **kwargs)
        progress.update(task, description=f"{task_name} ✅")
    return result