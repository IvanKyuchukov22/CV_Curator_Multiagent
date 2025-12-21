from crewai import Task
from pydantic import BaseModel, Field
from typing import List


class MonthlyLearning(BaseModel):
    month: int = Field(..., ge=1, le=6)
    focus_skills: List[str]
    resources: List[str]
    time_commitment: str


class ProjectIdea(BaseModel):
    title: str
    description: str
    skills_practiced: List[str]
    estimated_duration: str


class SkillGapAnalysis(BaseModel):
    missing_required_skills: List[str]
    missing_preferred_skills: List[str]
    partially_covered_skills: List[str]
    learning_roadmap: List[MonthlyLearning]
    project_ideas: List[ProjectIdea]
    priority_explanation: str


def skill_gap_task(agent):
    return Task(
        agent=agent,
        description=(
            "Using the job requirements from the job analysis task and the optimized resume "
            "from the resume optimization task, perform a comprehensive skill gap analysis.\n\n"
            "You have access to:\n"
            "- Structured job requirements from the Job Analysis task"
            "- The optimized resume produced in the Resume Optimization task"
            "Identify:\n"
            "1. Required skills missing from the candidate's resume\n"
            "2. Preferred skills missing from the candidate's resume\n"
            "3. Skills that are partially covered but need strengthening\n\n"
            "Then create a 3-6 month learning roadmap that:\n"
            "- Breaks down learning into monthly focus areas\n"
            "- Suggests specific resources (courses, books, tutorials)\n"
            "- Estimates realistic time commitments\n"
            "- Prioritizes high-impact skills for this specific job\n\n"
            "Also suggest 3-5 hands-on project ideas that:\n"
            "- Help practice multiple missing skills\n"
            "- Are portfolio-worthy\n"
            "- Have clear deliverables\n"
            "- Can be completed in 2-4 weeks each\n\n"
            "Explain the prioritization logic (why certain skills come first)."
        ),
        expected_output=(
            "Return a structured skill gap analysis with missing skills categorized by "
            "priority, a month-by-month learning roadmap, project ideas, and an explanation "
            "of the learning strategy."
        ),
        output_pydantic=SkillGapAnalysis
    )