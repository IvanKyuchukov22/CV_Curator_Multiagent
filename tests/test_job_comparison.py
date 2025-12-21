import pytest
from tools.job_comparison import generate_job_comparison


def test_generate_job_comparison():
    """Test job comparison ranking."""
    summary = [
        {"job": "job_a", "match_score": 85.0, "keywords_added": ["Python", "SQL"]},
        {"job": "job_b", "match_score": 92.0, "keywords_added": ["Python"]},
        {"job": "job_c", "match_score": 78.0, "keywords_added": ["SQL"]},
    ]

    comparison = generate_job_comparison(summary)

    # Check ranking is correct (by score descending)
    assert comparison.results[0].job_name == "job_b"
    assert comparison.results[0].rank == 1
    assert comparison.results[0].match_score == 92.0

    assert comparison.results[1].job_name == "job_a"
    assert comparison.results[1].rank == 2

    assert comparison.results[2].job_name == "job_c"
    assert comparison.results[2].rank == 3

    # Check recommendation
    assert "job_b" in comparison.top_recommendation
    assert "92" in comparison.top_recommendation


def test_job_comparison_single_job():
    """Test comparison with single job."""
    summary = [
        {"job": "job_a", "match_score": 85.0, "keywords_added": ["Python"]},
    ]

    comparison = generate_job_comparison(summary)

    assert len(comparison.results) == 1
    assert comparison.results[0].rank == 1