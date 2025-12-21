from pydantic import BaseModel
from typing import List

class ResumeChange(BaseModel):
    change_type: str  # "addition", "removal", "modification"
    content: str
    reason: str
    job_reference: str  # specific quote from job posting


class ChangeJustification(BaseModel):
    changes: List[ResumeChange]
    summary: str


def generate_change_justifications(
        original_resume: str,
        optimized_resume: str,
        added_keywords: List[str],
        removed_content: List[str],
        job_requirements
) -> ChangeJustification:
    changes = []

    # Analyze additions
    for keyword in added_keywords:
        # Simple heuristic: find which job requirement this keyword addresses
        reason = f"Added to align with job requirements"
        job_ref = "N/A"

        # Check required skills
        if keyword in job_requirements.required_skills:
            reason = "Keyword alignment with required skill"
            job_ref = f"Required Skill: {keyword}"
        # Check preferred skills
        elif keyword in job_requirements.preferred_skills:
            reason = "Keyword alignment with preferred skill"
            job_ref = f"Preferred Skill: {keyword}"
        # Check keywords
        elif keyword in job_requirements.keywords:
            reason = "Strategic keyword alignment"
            job_ref = f"Job Keyword: {keyword}"

        changes.append(ResumeChange(
            change_type="addition",
            content=keyword,
            reason=reason,
            job_reference=job_ref
        ))

    # Analyze removals
    for removed in removed_content:
        changes.append(ResumeChange(
            change_type="removal",
            content=removed,
            reason="De-emphasized irrelevant content to focus on job-relevant experience",
            job_reference="N/A"
        ))

    # Generate summary
    summary = (
        f"Made {len(added_keywords)} keyword additions and {len(removed_content)} content removals "
        f"to increase alignment with the job posting for '{job_requirements.title}'."
    )

    return ChangeJustification(changes=changes, summary=summary)