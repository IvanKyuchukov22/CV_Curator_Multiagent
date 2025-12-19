from crewai import Task
from pydantic import BaseModel
from typing import List


class JobRequirements(BaseModel):
    title: str
    required_skills: List[str]
    preferred_skills: List[str]
    responsibilities: List[str]
    keywords: List[str]


def job_analysis_task(agent, job_text: str):
    return Task(
        agent=agent,
        description=(
            "Analyze the following job posting and extract structured requirements.\n\n"
            f"{job_text}"
        ),
        expected_output=(
            "Return a JSON object with: title, required_skills, preferred_skills, "
            "responsibilities, and keywords."
        ),
        output_pydantic=JobRequirements
    )
