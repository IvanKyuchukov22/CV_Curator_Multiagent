from pydantic import BaseModel
from typing import Set
from typing import List
import re



class SkillCoverage(BaseModel):
    skill: str
    category: str  # "required" or "preferred"
    present_before: bool
    present_after: bool
    coverage_gained: bool


class CoverageHeatmap(BaseModel):
    coverage_items: List[SkillCoverage]
    total_required: int
    covered_required_before: int
    covered_required_after: int
    total_preferred: int
    covered_preferred_before: int
    covered_preferred_after: int
    coverage_gain_percentage: float


def normalize_text(text: str) -> str:
    """Lowercase and remove punctuation."""
    return re.sub(r"[^\w\s]", " ", text.lower())


def tokenize(text: str) -> Set[str]:
    """Tokenize text into a set of words."""
    return set(normalize_text(text).split())


def check_skill_presence(text: str, skill: str) -> bool:
    """
    Robust skill presence detection.

    Uses:
    1. Exact match
    2. Token overlap match
    """
    text_norm = normalize_text(text)
    skill_norm = normalize_text(skill)

    # Exact substring match
    if skill_norm in text_norm:
        return True

    # Token overlap match
    skill_tokens = tokenize(skill_norm)
    text_tokens = tokenize(text_norm)

    # Require meaningful overlap (avoid false positives)
    overlap = skill_tokens & text_tokens
    return len(overlap) >= max(1, len(skill_tokens) // 2)


def generate_keyword_coverage(
        original_resume: str,
        optimized_resume: str,
        job_requirements
) -> CoverageHeatmap:
    """
    Generate a keyword coverage heatmap comparing before/after optimization.
    """
    coverage_items = []

    # Analyze required skills
    for skill in job_requirements.required_skills:
        present_before = check_skill_presence(original_resume, skill)
        present_after = check_skill_presence(optimized_resume, skill)

        coverage_items.append(SkillCoverage(
            skill=skill,
            category="required",
            present_before=present_before,
            present_after=present_after,
            coverage_gained=(not present_before and present_after)
        ))

    # Analyze preferred skills
    for skill in job_requirements.preferred_skills:
        present_before = check_skill_presence(original_resume, skill)
        present_after = check_skill_presence(optimized_resume, skill)

        coverage_items.append(SkillCoverage(
            skill=skill,
            category="preferred",
            present_before=present_before,
            present_after=present_after,
            coverage_gained=(not present_before and present_after)
        ))

    # Calculate statistics
    required_items = [c for c in coverage_items if c.category == "required"]
    preferred_items = [c for c in coverage_items if c.category == "preferred"]

    total_required = len(required_items)
    covered_required_before = sum(1 for c in required_items if c.present_before)
    covered_required_after = sum(1 for c in required_items if c.present_after)

    total_preferred = len(preferred_items)
    covered_preferred_before = sum(1 for c in preferred_items if c.present_before)
    covered_preferred_after = sum(1 for c in preferred_items if c.present_after)

    # Calculate improvement
    total_skills = total_required + total_preferred
    if total_skills > 0:
        before_coverage = (covered_required_before + covered_preferred_before) / total_skills
        after_coverage = (covered_required_after + covered_preferred_after) / total_skills

        if before_coverage == 0:
            coverage_gain = after_coverage * 100
        else:
            coverage_gain = ((after_coverage - before_coverage) / before_coverage) * 100
    else:
        coverage_gain = 0.0

    return CoverageHeatmap(
        coverage_items=coverage_items,
        total_required=total_required,
        covered_required_before=covered_required_before,
        covered_required_after=covered_required_after,
        total_preferred=total_preferred,
        covered_preferred_before=covered_preferred_before,
        covered_preferred_after=covered_preferred_after,
        coverage_gain_percentage=round(coverage_gain, 2)
    )