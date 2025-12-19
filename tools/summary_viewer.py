from rich.console import Console
from rich.table import Table


def print_summary_table(summary):
    table = Table(title="Batch Job Application Results")

    table.add_column("Job", style="bold")
    table.add_column("Match Score", justify="right")
    table.add_column("Keywords Added")

    for item in summary:
        table.add_row(
            item["job"],
            f"{item['match_score']:.2f}",
            ", ".join(item["keywords_added"])
        )

    Console().print(table)
