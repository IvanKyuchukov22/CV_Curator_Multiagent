from crewai import Task
from pydantic import BaseModel


class CoverLetter(BaseModel):
    cover_letter_text: str


def cover_letter_task(agent):
    return Task(
        agent=agent,
        description=(
            "Using the job requirements from the job analysis task and the optimized resume "
            "from the resume optimization task, generate a personalized cover letter.\n\n"
            "The cover letter should:\n"
            "- Address the specific role and company\n"
            "- Highlight relevant experience and skills from the optimized resume\n"
            "- Demonstrate enthusiasm and cultural fit\n"
            "- Be professional, concise (3-4 paragraphs), and compelling\n"
            "- Use specific examples that align with job requirements\n\n"
            "Do not use placeholder text like '[Company Name]' or '[Your Name]'. "
            "Use the actual information from the resume and job posting."
        ),
        expected_output=(
            "Return a complete, ready-to-send cover letter in professional format."
        ),
        output_pydantic=CoverLetter
    )