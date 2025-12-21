from pydantic import BaseModel
from typing import List


class JobComparisonResult(BaseModel):
    job_name: str
    match_score: float
    rank: int
    recommendation: str
    key_strengths: List[str]
    key_gaps: List[str]


class JobComparisonReport(BaseModel):
    results: List[JobComparisonResult]
    top_recommendation: str
    comparison_summary: str


def generate_job_comparison(summary: List[dict]) -> JobComparisonReport:
    """
    Generate a ranked comparison report from batch processing results.
    """
    # Sort by match score (descending)
    sorted_jobs = sorted(summary, key=lambda x: x["match_score"], reverse=True)

    results = []
    for rank, job_data in enumerate(sorted_jobs, start=1):
        # Generate recommendation based on rank
        if rank == 1:
            recommendation = "APPLY FIRST - Highest match"
        elif rank <= 3:
            recommendation = "STRONG CANDIDATE - Apply soon"
        else:
            recommendation = "CONSIDER - Lower priority"

        # Extract strengths (simplified - in production, use more data)
        key_strengths = job_data.get("keywords_added", [])[:3]

        # Identify gaps (simplified)
        key_gaps = ["Additional analysis needed"]

        results.append(JobComparisonResult(
            job_name=job_data["job"],
            match_score=job_data["match_score"],
            rank=rank,
            recommendation=recommendation,
            key_strengths=key_strengths,
            key_gaps=key_gaps
        ))

    # Generate overall summary
    top_job = sorted_jobs[0]["job"]
    top_score = sorted_jobs[0]["match_score"]

    comparison_summary = (
        f"Analyzed {len(sorted_jobs)} job opportunities. "
        f"Top match: '{top_job}' with {top_score:.1f}% alignment. "
        f"Recommend applying to top 3 positions in ranked order."
    )

    return JobComparisonReport(
        results=results,
        top_recommendation=f"Apply to '{top_job}' first (Match: {top_score:.1f}%)",
        comparison_summary=comparison_summary
    )