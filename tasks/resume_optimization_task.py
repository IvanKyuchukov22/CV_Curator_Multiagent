from crewai import Task
from pydantic import BaseModel, Field
from typing import List


class OptimizedResume(BaseModel):
    match_score: float = Field(..., ge=0, le=100)
    added_keywords: List[str]
    removed_content: List[str]
    optimized_resume_text: str
    resume_diff: List[str] = []


def resume_optimization_task(agent, resume_text: str):
    return Task(
        agent=agent,
        description=(
            "Using the resume and the structured job requirements "
            "extracted in the previous task, rewrite the resume "
            "to better match the job.\n\n"
            f"RESUME:\n{resume_text}"
        ),
        expected_output=(
            "Return an optimized resume, a match score (0–100), "
            "a list of added keywords, and removed content."
        ),
        output_pydantic=OptimizedResume
    )
