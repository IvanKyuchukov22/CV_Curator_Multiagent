import os
import json
from batch_run import run_batch
from tools.job_comparison import generate_job_comparison
from rich.console import Console
from rich.table import Table


def print_comparison_table(comparison_report):
    """Print job comparison results in a formatted table."""
    console = Console()

    table = Table(title=" Job Market Comparison - Ranked Recommendations")

    table.add_column("Rank", style="bold cyan", justify="center")
    table.add_column("Job", style="bold")
    table.add_column("Match Score", justify="right")
    table.add_column("Recommendation", style="bold yellow")
    table.add_column("Key Strengths")

    for result in comparison_report.results:
        if result.rank == 1:
            rec_style = "bold green"
        elif result.rank <= 3:
            rec_style = "yellow"
        else:
            rec_style = "white"

        table.add_row(
            str(result.rank),
            result.job_name,
            f"{result.match_score:.1f}%",
            f"[{rec_style}]{result.recommendation}[/{rec_style}]",
            ", ".join(result.key_strengths[:2])
        )

    console.print(table)
    console.print(f"\n[bold green]Top Recommendation:[/bold green] {comparison_report.top_recommendation}")
    console.print(f"\n[bold]Summary:[/bold] {comparison_report.comparison_summary}\n")


def main():
    print("JOB MARKET COMPARISON MODE")
    print("\nThis mode evaluates your resume against multiple job postings")
    print("and ranks them by compatibility.\n")

    # Run batch processing
    summary = run_batch()

    # Generate comparison report
    print("GENERATING COMPARISON REPORT")

    comparison_report = generate_job_comparison(summary)

    # Save comparison report
    OUTPUT_DIR = "data/outputs"
    report_path = os.path.join(OUTPUT_DIR, "job_comparison_report.json")

    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(comparison_report.model_dump(), f, indent=2)

    print(f" Comparison report saved to {report_path}\n")

    # Display comparison table
    print_comparison_table(comparison_report)


if __name__ == "__main__":
    main()