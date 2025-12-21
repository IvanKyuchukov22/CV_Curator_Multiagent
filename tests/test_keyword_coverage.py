import pytest
from tools.keyword_coverage import check_skill_presence, generate_keyword_coverage
from tasks.job_analysis_task import JobRequirements


def test_check_skill_presence():
    """Test skill detection in text."""
    text = "I have experience with Python and SQL databases."

    assert check_skill_presence(text, "Python") == True
    assert check_skill_presence(text, "SQL") == True
    assert check_skill_presence(text, "Java") == False
    assert check_skill_presence(text, "python") == True


def test_generate_keyword_coverage():
    """Test keyword coverage heatmap generation."""
    original_resume = "Experience with Python and Git."
    optimized_resume = "Experience with Python, SQL, Git, and Tableau."

    job_requirements = JobRequirements(
        title="Data Analyst",
        required_skills=["Python", "SQL"],
        preferred_skills=["Tableau", "Git"],
        responsibilities=["Analyze data"],
        keywords=["Python", "SQL", "Data"]
    )

    coverage = generate_keyword_coverage(
        original_resume,
        optimized_resume,
        job_requirements
    )

    # Check statistics
    assert coverage.total_required == 2
    assert coverage.covered_required_before == 1  # Only Python
    assert coverage.covered_required_after == 2  # Python + SQL

    # Check improvement
    assert coverage.coverage_gain_percentage > 0

    # Check specific skills
    sql_coverage = next(c for c in coverage.coverage_items if c.skill == "SQL")
    assert sql_coverage.present_before == False
    assert sql_coverage.present_after == True
    assert sql_coverage.coverage_gained == True


def test_keyword_coverage_empty_skills():
    """Test coverage with no skills."""
    original_resume = "Generic resume text."
    optimized_resume = "Generic resume text."

    job_requirements = JobRequirements(
        title="Test Job",
        required_skills=[],
        preferred_skills=[],
        responsibilities=[],
        keywords=[]
    )

    coverage = generate_keyword_coverage(
        original_resume,
        optimized_resume,
        job_requirements
    )

    assert coverage.total_required == 0
    assert coverage.total_preferred == 0
    assert coverage.coverage_gain_percentage == 0.0