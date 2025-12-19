from crewai import Crew
from agents.job_analysis_agent import job_analysis_agent
from agents.resume_optimizer_agent import resume_optimizer_agent
from tasks.job_analysis_task import job_analysis_task
from tasks.resume_optimization_task import resume_optimization_task


def create_crew(llm, job_text, resume_text):
    job_agent = job_analysis_agent(llm)
    resume_agent = resume_optimizer_agent(llm)

    analysis_task = job_analysis_task(job_agent, job_text)
    optimization_task = resume_optimization_task(
        resume_agent,
        resume_text
    )

    return Crew(
        agents=[job_agent, resume_agent],
        tasks=[analysis_task, optimization_task],
        verbose=True
    )
