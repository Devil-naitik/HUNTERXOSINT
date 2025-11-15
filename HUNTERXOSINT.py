import requests
import json
import sys
from rich import print
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text

console = Console()
BASE_URL = "https://demon.taitanx.workers.dev"

# === HEADER / HUNTER-X LOGO BANNER ===
# ------------------------------
# HUNTER-X Banner (Rich)
# Paste this at the top of api.py and call show_banner()
# Requires: pip install rich
# ------------------------------

from rich.console import Console
from rich.panel import Panel
from rich.align import Align
from rich.text import Text

console = Console()

def show_banner():
    # Big title made with monospace ASCII-ish lines for good terminal look
    ascii_art = r"""
  ▗▖ ▗▖▗▖ ▗▖▗▖  ▗▖▗▄▄▄▖▗▄▄▄▖▗▄▄▖ ▗▖  ▗▖
  ▐▌ ▐▌▐▌ ▐▌▐▛▚▖▐▌  █  ▐▌   ▐▌ ▐▌ ▝▚▞▘
 ▐▛▀▜▌▐▌ ▐▌▐▌ ▝▜▌  █  ▐▛▀▀▘▐▛▀▚▖  ▐▌
  ▐▌ ▐▌▝▚▄▞▘▐▌  ▐▌  █  ▐▙▄▄▖▐▌ ▐▌▗▞▘▝▚▖"""

    title = Text(ascii_art, justify="center")
    title.stylize("bold cyan")
    
    subtitle = Text("HUNTERX OSINT", style="bold white", justify="center")
    subtitle.pad_left(1)

    meta = Text.assemble(
        ("Credit: ", "bold"),
        ("@hunter_x_admin\n", "bold green"),
        ("Developer: ", "bold"),
        ("@hunter_x_admin", "bold green")
    )

    # Panel containing everything
    content = Align.center(
        Panel(
            Align.center(title + "\n" + subtitle + "\n\n" + meta),
            padding=(1, 4),
            border_style="bright_magenta",
            subtitle_align="center"
        ),
        vertical="middle"
    )

    console.clear()
    console.print(content)
    console.print()  # extra newline after banner

# Example: call on start
# === VEHICLE SEARCH ===
def search_vehicle():
    number = input("Enter Vehicle Number: ").strip().upper()
    url = f"{BASE_URL}?vehicle={number}"
    show_request(url)
    show_response(url)

# === NUMBER SEARCH ===
def search_number():
    number = input("Enter Number: ").strip()
    url = f"{BASE_URL}?number={number}"
    show_request(url)
    show_response(url)

# === MOBILE SEARCH ===
def search_mobile():
    mobile = input("Enter Mobile Number: ").strip()
    url = f"{BASE_URL}?mobile={mobile}"
    show_request(url)
    show_response(url, mobile_mode=True)

# === AADHAR SEARCH ===
def search_aadhar():
    aadhar = input("Enter Aadhar Number: ").strip()
    url = f"{BASE_URL}?aadhar={aadhar}"
    show_request(url)
    show_response(url)
# === Common Request & Display ===
def show_request(url):
    print(f"\n[cyan]Requesting:[/]{url} [yellow][/]")
def show_response(url, mobile_mode=False):
    try:
        response = requests.get(url)
        status_color = "green" if response.status_code == 200 else "red"
        print(f"Status: [{status_color}]{response.status_code}[/]\n")

        if response.status_code == 200:
            try:
                data = response.json()
            except json.JSONDecodeError:
                print("[red]❌ Invalid JSON response[/red]")
                print(response.text)
                return

            console.rule("[bold green]RESULT[/bold green]")

            # Add credit/developer
            if isinstance(data, dict):
                data["credit"] = "@hunter_x_admin"
                data["developer"] = "@hunter_x_admin"

            # === Mobile mode with "data" list ===
            if mobile_mode and isinstance(data, dict) and "data" in data:
                for i, entry in enumerate(data["data"], start=1):
                    table = Table(title=f"📱 Result {i}", show_lines=True)
                    table.add_column("Field", style="cyan", no_wrap=True)
                    table.add_column("Value", style="yellow")
                    for k, v in entry.items():
                        table.add_row(k, str(v) if v else "N/A")
                    console.print(table)

            # === If data is list (Aadhar API often returns list) ===
            elif isinstance(data, list):
                for i, entry in enumerate(data, start=1):
                    table = Table(title=f"📄 Result {i}", show_lines=True)
                    table.add_column("Field", style="cyan")
                    table.add_column("Value", style="yellow")
                    for k, v in entry.items():
                        table.add_row(k, str(v) if v else "N/A")
                    console.print(table)

            # === If data is dict with inner "data" list ===
            elif isinstance(data, dict) and "data" in data and isinstance(data["data"], list):
                for i, entry in enumerate(data["data"], start=1):
                    table = Table(title=f"📄 Result {i}", show_lines=True)
                    table.add_column("Field", style="cyan")
                    table.add_column("Value", style="yellow")
                    for k, v in entry.items():
                        table.add_row(k, str(v) if v else "N/A")
                    console.print(table)

            # === Plain dict ===
            elif isinstance(data, dict):
                table = Table(title="🧾 API Result", show_lines=True)
                table.add_column("Field", style="cyan")
                table.add_column("Value", style="yellow")
                for k, v in data.items():
                    if isinstance(v, (dict, list)):
                        table.add_row(k, json.dumps(v, indent=2, ensure_ascii=False))
                    else:
                        table.add_row(k, str(v) if v else "N/A")
                console.print(table)

            else:
                print(f"[yellow]{data}[/yellow]")

            # === Show Credit/Developer ===
            if isinstance(data, (dict, list)):
                print()
                print(Panel.fit(
                    f"[bold blue]Credit:[/] @hunter_x_admin\n[bold blue]Developer:[/] @hunter_x_admin"
                ))

        else:
            print("[red]❌ Request Failed[/red]")

    except Exception as e:
        print(f"[red]⚠️ Error:[/] {e}")

# === MAIN MENU ===
def main():
    show_banner()
    while True:
        console.rule("[bold magenta]API MENU[/bold magenta]")
        print("[bold cyan]1)[/] Number")
        print("[bold cyan]2)[/] Vehicle")
        print("[bold cyan]3)[/] Mobile")
        print("[bold cyan]4)[/] Aadhar")
        print("[bold cyan]0)[/] Exit\n")

        choice = input("Enter choice: ").strip()
        print()

        if choice == "1":
            search_number()
        elif choice == "2":
            search_vehicle()
        elif choice == "3":
            search_mobile()
        elif choice == "4":
            search_aadhar()
        elif choice == "0":
            print("[green]👋 Exiting... Bye![/green]")
            sys.exit()
        else:
            print("[red]❌ Invalid choice, try again.[/red]")

# === Run Program ===
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[red]Program stopped by user.[/red]")
