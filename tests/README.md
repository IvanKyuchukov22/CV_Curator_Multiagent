# Test Suite

## Running Tests

Install pytest:
```bash
  pip install pytest pytest-cov
```

Run all tests:
```bash
  pytest tests/ -v
```

Run with coverage:
```bash
  pytest tests/ --cov=tools --cov=agents --cov=tasks -v
```

Run specific test file:
```bash
  pytest tests/test_keyword_coverage.py -v
```

## Test Structure

- `test_keyword_coverage.py` - Tests skill detection and coverage heatmap
- `test_explainability.py` - Tests resume change justifications
- `test_matching.py` - Tests TF-IDF match score calculation
- `test_job_comparison.py` - Tests job ranking logic

Agents and tasks use LLMs, so coverage is lower by design.