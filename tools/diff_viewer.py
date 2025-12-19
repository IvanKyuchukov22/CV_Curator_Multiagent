from rich.console import Console
from rich.text import Text


def print_colored_diff(diff_lines):
    console = Console()

    for line in diff_lines:
        text = Text(line)

        if line.startswith("+"):
            text.stylize("bold green")
        elif line.startswith("-"):
            text.stylize("bold red")
        elif line.startswith("@"):
            text.stylize("bold cyan")

        console.print(text)
