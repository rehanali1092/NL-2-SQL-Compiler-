from __future__ import annotations

from rich.console import Console
from rich.panel import Panel

_console = Console()


def lexical_error(msg: str) -> None:
    _console.print(Panel(msg, title="Lexical Error", border_style="red"))


def parse_error(msg: str) -> None:
    _console.print(Panel(msg, title="Parse Error", border_style="yellow"))


def semantic_error(msg: str) -> None:
    _console.print(Panel(msg, title="Semantic Error", border_style="blue"))


def warning(msg: str) -> None:
    _console.print(Panel(msg, title="Warning", border_style="green"))
