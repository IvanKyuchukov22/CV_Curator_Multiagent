from pydantic import BaseModel
from typing import List


class MatchScoreExplanation(BaseModel):
    overall_score: float
    keyword_coverage_score: float
    experience_alignment_score: float
    skill_depth_score: float
    explanation: str
    strengths: List[str]
    weaknesses: List[str]


def generate_match_explanation(
        match_score: float,
        coverage_heatmap,
        added_keywords: List[str],
        job_requirements
) -> MatchScoreExplanation:
    """
    Generate an interpretable explanation for the match score.
    """
    # Calculate component scores
    total_skills = coverage_heatmap.total_required + coverage_heatmap.total_preferred
    covered_skills = (coverage_heatmap.covered_required_after +
                      coverage_heatmap.covered_preferred_after)

    keyword_coverage = (covered_skills / total_skills * 100) if total_skills > 0 else 0

    # Heuristic scores (in production, these would be more sophisticated)
    experience_alignment = match_score * 0.9
    skill_depth = min(100, len(added_keywords) * 10)

    # Generate explanation
    before_coverage_pct = (
            (coverage_heatmap.covered_required_before + coverage_heatmap.covered_preferred_before)
            / total_skills * 100
    ) if total_skills > 0 else 0

    after_coverage_pct = keyword_coverage

    explanation = (
        f"Overall match score of {match_score:.1f}% reflects strong alignment. "
        f"Keyword coverage is {after_coverage_pct:.1f}% "
        f"({covered_skills}/{total_skills} skills present). "
        f"Coverage increased from {before_coverage_pct:.1f}% "
        f"to {after_coverage_pct:.1f}% after optimization."
    )

    # Identify strengths
    strengths = []
    if coverage_heatmap.covered_required_after >= coverage_heatmap.total_required * 0.8:
        strengths.append("Excellent coverage of required skills")
    if len(added_keywords) >= 5:
        strengths.append(f"Added {len(added_keywords)} relevant keywords")
    if match_score >= 85:
        strengths.append("High overall compatibility with job requirements")

    # Identify weaknesses
    weaknesses = []
    missing_required = coverage_heatmap.total_required - coverage_heatmap.covered_required_after
    if missing_required > 0:
        weaknesses.append(f"{missing_required} required skills not demonstrated in resume")
    if coverage_heatmap.covered_preferred_after < coverage_heatmap.total_preferred * 0.5:
        weaknesses.append("Limited coverage of preferred skills")

    return MatchScoreExplanation(
        overall_score=match_score,
        keyword_coverage_score=round(keyword_coverage, 2),
        experience_alignment_score=round(experience_alignment, 2),
        skill_depth_score=round(skill_depth, 2),
        explanation=explanation,
        strengths=strengths,
        weaknesses=weaknesses
    )