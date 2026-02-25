from rich.console import Console
from rich.panel import Panel
from rich.text import Text

console = Console()

def show_banner():
    banner_text = Text("""
██████╗ ███████╗ ██████╗ ██████╗ ███╗   ██╗███████╗
██╔══██╗██╔════╝██╔════╝██╔═══██╗████╗  ██║██╔════╝
██████╔╝█████╗  ██║     ██║   ██║██╔██╗ ██║█████╗  
██╔══██╗██╔══╝  ██║     ██║   ██║██║╚██╗██║██╔══╝  
██║  ██║███████╗╚██████╗╚██████╔╝██║ ╚████║███████╗
╚═╝  ╚═╝╚══════╝ ╚═════╝ ╚═════╝ ╚═╝  ╚═══╝╚══════╝
    ReconForge - Pentest Recon Tool
""", style="bold green")

    console.print(Panel(banner_text, border_style="red"))

