from crewai import Crew
from agents.job_analysis_agent import job_analysis_agent
from agents.resume_optimizer_agent import resume_optimizer_agent
from agents.cover_letter_agent import cover_letter_agent
from agents.interview_prep_agent import interview_prep_agent
from agents.skill_gap_agent import skill_gap_agent
from tasks.job_analysis_task import job_analysis_task
from tasks.resume_optimization_task import resume_optimization_task
from tasks.cover_letter_task import cover_letter_task
from tasks.interview_prep_task import interview_prep_task
from tasks.skill_gap_task import skill_gap_task


def create_crew(llm, job_text, resume_text):
    job_agent = job_analysis_agent(llm)
    resume_agent = resume_optimizer_agent(llm)
    cover_agent = cover_letter_agent(llm)
    interview_agent = interview_prep_agent(llm)
    gap_agent = skill_gap_agent(llm)  # NEW

    analysis_task = job_analysis_task(job_agent, job_text)
    optimization_task = resume_optimization_task(resume_agent, resume_text)
    cover_task = cover_letter_task(cover_agent)
    interview_task = interview_prep_task(interview_agent)
    gap_task = skill_gap_task(gap_agent)  # NEW

    return Crew(
        agents=[job_agent, resume_agent, cover_agent, interview_agent, gap_agent],
        tasks=[analysis_task, optimization_task, cover_task, interview_task, gap_task],
        verbose=True
    )