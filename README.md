# Multi-Agent Career Optimization Platform

A CrewAI-based multi-agent system for intelligent job application optimization.

**Academic Project**: DAI 6 (Multi-Agent AI Systems)

## Features

- Optimized resume tailored to job postings
- Personalized cover letters
- Interview preparation with questions and talking points
- Skill gap analysis with 3-6 month learning roadmap
- Explainability reports (why each change was made)
- Keyword coverage analysis (before/after comparison)
- Job ranking and comparison

## Quick Start

### Installation
```bash
# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Install dependencies
pip install crewai pydantic scikit-learn rich pytest pytest-cov
```

### Configure LLM

**OpenAI (Default):**
```bash
export OPENAI_API_KEY="sk-your-key-here"
```

**Ollama (Local):**

Edit `llm/openai_llm.py`:
```python
def get_openai_llm(model: str = "ollama/mistral", temperature: float = 0.2):
    return LLM(model=model, temperature=temperature, base_url="http://localhost:11434")
```

**Other Providers:**
- Anthropic: `model="anthropic/claude-3-5-sonnet-20241022"`, set `ANTHROPIC_API_KEY`
- Google: `model="gemini/gemini-pro"`, set `GEMINI_API_KEY`
- Azure: `model="azure/gpt-4"`, set `AZURE_API_KEY`

### Run
```bash
# Single job
python main.py

# Batch mode (multiple jobs)
python batch_run.py

# Job comparison (ranking)
python job_comparison.py
```

## Architecture
```
Job Posting + Resume
        ↓
Job Analysis Agent → Extract requirements
        ↓
Resume Optimizer → Rewrite resume
        ↓
    ┌───┴───┬───────┬─────────┐
    ↓       ↓       ↓         ↓
 Cover   Interview  Skill  Evaluation
 Letter   Prep      Gap    Tools
        ↓
9 Output Files per Job
```

### Agents

| Agent | Purpose | Output |
|-------|---------|--------|
| Job Analysis | Extract requirements, skills, keywords | JobRequirements |
| Resume Optimizer | Rewrite resume for job alignment | OptimizedResume + score |
| Cover Letter | Generate personalized letter | CoverLetter |
| Interview Prep | Create questions + talking points | InterviewPreparation |
| Skill Gap | Identify missing skills + roadmap | SkillGapAnalysis |

## Output Files

Text files in `data/outputs/`:
- `optimized_resume.txt`
- `cover_letter.txt`
- `interview_prep.txt`

JSON analysis files:
- `skill_gap_analysis.json` - Missing skills + learning roadmap
- `keyword_coverage.json` - Before/after skill comparison
- `change_justifications.json` - Explanation for each change
- `match_evaluation.json` - Detailed score breakdown
- `execution_trace_<uuid>.json` - Agent execution log
- `metadata.json` - Summary metrics

## Testing
```bash
# Run all tests
pytest tests/ -v

# With coverage
pytest tests/ --cov=tools --cov=utils -v
```

## Project Structure
```
.
├── agents/              # Agent definitions
├── tasks/               # Task definitions with prompts
├── tools/               # Evaluation and analysis logic
├── utils/               # Execution tracing
├── llm/                 # LLM configuration
├── data/
│   ├── jobs/           # Job postings (.txt files)
│   ├── resumes/        # Resume files
│   └── outputs/        # Generated outputs
├── tests/              # Test suite
├── main.py             # Single job CLI
├── batch_run.py        # Batch processing CLI
└── job_comparison.py   # Job ranking CLI
```

## Customization

**Add jobs:** Place `.txt` files in `data/jobs/`

**Change resume:** Update `data/resumes/base_resume.txt`

**Modify prompts:** Edit `tasks/*.py` files

**Adjust creativity:**
```python
llm = get_openai_llm(model="gpt-4o-mini", temperature=0.5)  # 0.0-1.0
```

## Key Features

### Explainability
Every resume change includes what changed, why, and which job requirement caused it.

### Skill Gap Analysis
Identifies missing skills, creates monthly learning plan, suggests portfolio projects.

### Keyword Coverage
Before/after comparison showing added skills and improvement percentage.

### Execution Tracing
Unique run ID, agent timestamps, observability

### Job Comparison
Ranks jobs by compatibility, recommends application order

## Troubleshooting

| Problem | Solution |
|---------|----------|
| Model not found error | Check API key and model name |
| ImportError | Ensure all required files created |
| No outputs | Check `data/outputs/` exists |
