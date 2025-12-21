import pytest
from tools.matching import calculate_match_score


def test_calculate_match_score():
    """Test TF-IDF based match score calculation."""
    resume = "I have experience with Python, SQL, and data analysis."
    keywords = ["Python", "SQL", "data analysis"]

    score = calculate_match_score(resume, keywords)

    # Score should be reasonable (between 0 and 100)
    assert 0 <= score <= 100
    assert score > 50  # Should have decent match


def test_match_score_no_overlap():
    """Test match score with no keyword overlap."""
    resume = "I have experience with Java and C++."
    keywords = ["Python", "SQL"]

    score = calculate_match_score(resume, keywords)

    # Score should be low but not necessarily zero (TF-IDF may find some similarity)
    assert 0 <= score <= 100
    assert score < 50  # Should be low match