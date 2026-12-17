
import os
import sys
import time
import socket
import hashlib
import base64
import secrets
import string
import platform
import subprocess
import urllib.request
from urllib.parse import urlparse
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich.prompt import Prompt, IntPrompt
from rich.progress import Progress, SpinnerColumn, TextColumn

console = Console()

TAG = "@grey_nethunter"
VERSION = "1.0"

def clear():
    os.system("clear")

def loading():
    with Progress(
        SpinnerColumn(),
        TextColumn("[bold cyan]Initializing Toolkit..."),
        console=console
    ) as progress:
        task = progress.add_task("", total=None)
        time.sleep(1)

def banner():
    title = Text()
    title.append("GREY ", style="bold white")
    title.append("NETHUNTER", style="bold bright_green")
    title.append("\n   PYTHON SECURITY TOOLKIT", style="bold cyan")

    console.print(Panel(
        title,
        border_style="bright_green",
        subtitle=f"[bold yellow]{TAG}[/]"
    ))

def header(name):
    console.print(Panel(
        f"[bold bright_cyan]{name}[/]",
        border_style="bright_magenta"
    ))

def pause():
    console.input("\n[bold yellow]Press ENTER to continue...[/]")

def public_ip():
    header("PUBLIC IP INFORMATION")
    try:
        req = urllib.request.Request(
            "https://api.ipify.org",
            headers={"User-Agent": "GreyToolkit"}
        )
        with urllib.request.urlopen(req, timeout=8) as r:
            ip = r.read().decode()
        console.print(f"[green]Public IP:[/] {ip}")
    except Exception as e:
        console.print(f"[red]Error: {e}[/]")

def dns_lookup():
    header("DNS LOOKUP")
    host = Prompt.ask("Enter domain")
    try:
        results = socket.getaddrinfo(host, None)
        ips = sorted(set(x[4][0] for x in results))
        for ip in ips:
            console.print(f"[green]IP:[/] {ip}")
    except Exception as e:
        console.print(f"[red]DNS Error: {e}[/]")

def ping_check():
    header("PING CHECK")
    host = Prompt.ask("Enter domain or IP")
    try:
        result = subprocess.run(
            ["ping", "-c", "1", "-W", "4", host],
            capture_output=True, text=True, timeout=7
        )
        console.print(result.stdout or result.stderr)
    except Exception as e:
        console.print(f"[red]Error: {e}[/]")

def website_status():
    header("WEBSITE STATUS")
    url = Prompt.ask("Website URL")
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    try:
        req = urllib.request.Request(
            url, headers={"User-Agent": "GreyToolkit"}
        )
        with urllib.request.urlopen(req, timeout=10) as response:
            console.print(f"[green]Status: ONLINE[/]")
            console.print(f"[cyan]HTTP Code: {response.status}[/]")
    except Exception as e:
        console.print(f"[red]Website check failed: {e}[/]")

def network_info():
    header("NETWORK INFORMATION")
    try:
        hostname = socket.gethostname()
        ip = socket.gethostbyname(hostname)
        console.print(f"[cyan]Hostname:[/] {hostname}")
        console.print(f"[green]Local IP:[/] {ip}")
    except Exception as e:
        console.print(f"[red]{e}[/]")

def password_generator():
    header("PASSWORD GENERATOR")
    length = IntPrompt.ask("Password length", default=16)
    if not 8 <= length <= 64:
        console.print("[red]Choose 8-64 characters.[/]")
        return

    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    password = ''.join(secrets.choice(chars) for _ in range(length))
    console.print(Panel(
        f"[bold bright_green]{password}[/]",
        title="Generated Password",
        border_style="green"
    ))

def password_checker():
    header("PASSWORD STRENGTH CHECKER")
    password = Prompt.ask("Enter a test password", password=True)

    score = sum([
        len(password) >= 12,
        any(c.islower() for c in password),
        any(c.isupper() for c in password),
        any(c.isdigit() for c in password),
        any(not c.isalnum() for c in password)
    ])

    levels = ["Very Weak", "Weak", "Fair", "Good", "Strong", "Very Strong"]
    color = "red" if score < 2 else "yellow" if score < 4 else "green"
    console.print(f"[{color}]Strength: {levels[score]}[/]")

def hash_generator():
    header("HASH GENERATOR")
    data = Prompt.ask("Enter text")
    console.print("[cyan]MD5:[/]", hashlib.md5(data.encode()).hexdigest())
    console.print("[green]SHA256:[/]", hashlib.sha256(data.encode()).hexdigest())
    console.print("[yellow]SHA512:[/]", hashlib.sha512(data.encode()).hexdigest())

def base64_tool():
    header("BASE64 ENCODER / DECODER")
    console.print("[1] Encode")
    console.print("[2] Decode")
    choice = Prompt.ask("Select", choices=["1", "2"])
    data = Prompt.ask("Enter text")

    try:
        if choice == "1":
            result = base64.b64encode(data.encode()).decode()
        else:
            result = base64.b64decode(data).decode()
        console.print(Panel(result, border_style="cyan"))
    except Exception:
        console.print("[red]Invalid input![/]")

def system_info():
    header("SYSTEM INFORMATION")
    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("Property", style="cyan")
    table.add_column("Value", style="green")

    table.add_row("OS", platform.system())
    table.add_row("Platform", platform.platform())
    table.add_row("Architecture", platform.machine())
    table.add_row("Python", platform.python_version())
    table.add_row("Hostname", socket.gethostname())

    console.print(table)

def port_check():
    header("SINGLE PORT STATUS CHECK")
    console.print("[yellow]Only check devices you own or have permission to test.[/]")
    host = Prompt.ask("Enter authorized host")
    port = IntPrompt.ask("Enter port (1-65535)")

    if not 1 <= port <= 65535:
        console.print("[red]Invalid port[/]")
        return

    try:
        with socket.create_connection((host, port), timeout=3):
            console.print("[green]Port is OPEN[/]")
    except (OSError, ValueError):
        console.print("[red]Port is CLOSED or unreachable[/]")

def about():
    header("ABOUT DEVELOPER")
    console.print(Panel(
        "[bold bright_green]GREY NETHUNTER TOOLKIT[/]\n\n"
        "[cyan]Developer:[/] GREY NETHUNTER\n"
        "[yellow]Tag:[/] @grey_nethunter\n"
        "[magenta]Version:[/] 1.0\n"
        "[green]Language:[/] Python\n"
        "[blue]Platform:[/] Termux Android\n\n"
        "Thank you for using my toolkit!",
        border_style="bright_green"
    ))

TOOLS = {
    "1": ("Public IP Information", public_ip),
    "2": ("DNS Lookup", dns_lookup),
    "3": ("Ping Checker", ping_check),
    "4": ("Website Status Checker", website_status),
    "5": ("Network Information", network_info),
    "6": ("Password Generator", password_generator),
    "7": ("Password Strength Checker", password_checker),
    "8": ("Hash Generator", hash_generator),
    "9": ("Base64 Encoder / Decoder", base64_tool),
    "10": ("System Information", system_info),
    "11": ("Single Port Checker", port_check),
    "12": ("About Developer", about),
}

def menu():
    while True:
        clear()
        banner()

        table = Table(
            title="MAIN MENU",
            border_style="bright_blue",
            header_style="bold bright_magenta"
        )
        table.add_column("ID", style="bold yellow", justify="center")
        table.add_column("TOOL NAME", style="bold white")

        for key, (name, _) in TOOLS.items():
            table.add_row(key, name)

        table.add_row("0", "[bold red]Exit Toolkit[/]")
        console.print(table)

        choice = Prompt.ask(
            "\n[bold bright_green]Select Tool[/]"
        )

        if choice == "0":
            console.print(Panel(
                f"[bold green]THANK YOU FOR USING GREY TOOLKIT[/]\n"
                f"[yellow]{TAG}[/]",
                border_style="bright_green"
            ))
            break

        if choice in TOOLS:
            clear()
            banner()
            try:
                TOOLS[choice][1]()
            except KeyboardInterrupt:
                console.print("\n[yellow]Operation cancelled.[/]")
            except Exception as e:
                console.print(f"[red]Error: {e}[/]")
            pause()
        else:
            console.print("[red]Invalid selection![/]")
            time.sleep(1)

if __name__ == "__main__":
    try:
        loading()
        menu()
    except KeyboardInterrupt:
        console.print("\n[red]Toolkit stopped.[/]")
