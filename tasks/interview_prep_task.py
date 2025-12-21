from crewai import Task
from pydantic import BaseModel
from typing import List


class InterviewQuestion(BaseModel):
    question: str
    talking_points: List[str]


class InterviewPreparation(BaseModel):
    questions: List[InterviewQuestion]


def interview_prep_task(agent):
    return Task(
        agent=agent,
        description=(
            "Using the job requirements from the job analysis task and the optimized resume "
            "from the resume optimization task, generate interview preparation materials.\n\n"
            "Generate 5-10 likely interview questions specific to this role, including:\n"
            "- Technical questions based on required skills\n"
            "- Behavioral questions related to responsibilities\n"
            "- Questions about experience and qualifications\n\n"
            "For each question, provide 3-5 bullet-point talking points that:\n"
            "- Reference specific experience from the resume\n"
            "- Align with job requirements\n"
            "- Are concrete and actionable\n"
            "- Help the candidate prepare structured responses"
        ),
        expected_output=(
            "Return a structured list of interview questions with corresponding talking points."
        ),
        output_pydantic=InterviewPreparation
    )