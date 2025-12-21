import pytest
from tools.explainability import generate_change_justifications
from tasks.job_analysis_task import JobRequirements


def test_generate_change_justifications():
    """Test resume change justification generation."""
    original_resume = "Experience with Python."
    optimized_resume = "Experience with Python and SQL."

    job_requirements = JobRequirements(
        title="Data Analyst",
        required_skills=["Python", "SQL"],
        preferred_skills=["Tableau"],
        responsibilities=["Analyze data"],
        keywords=["Python", "SQL"]
    )

    justification = generate_change_justifications(
        original_resume,
        optimized_resume,
        added_keywords=["SQL", "Data Analysis"],
        removed_content=[],
        job_requirements=job_requirements
    )

    # Check changes were generated
    assert len(justification.changes) >= 2

    # Check SQL addition
    sql_change = next((c for c in justification.changes if c.content == "SQL"), None)
    assert sql_change is not None
    assert sql_change.change_type == "addition"
    assert "Required Skill" in sql_change.job_reference

    # Check summary exists
    assert "keyword additions" in justification.summary.lower()