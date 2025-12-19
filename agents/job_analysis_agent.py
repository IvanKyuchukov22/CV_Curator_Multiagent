from agents.base_agents import create_base_agent

def job_analysis_agent(llm):
    return create_base_agent(
        role="Job Analysis Agent",
        goal="Extract structured job requirements from job postings",
        backstory=(
            "You are an expert HR analyst. You specialize in extracting "
            "skills, qualifications, and evaluation criteria from job ads."
        ),
        llm=llm
    )
