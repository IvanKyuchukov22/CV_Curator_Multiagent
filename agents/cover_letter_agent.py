from agents.base_agents import create_base_agent

def cover_letter_agent(llm):
    return create_base_agent(
        role="Cover Letter Agent",
        goal="Generate personalized, compelling cover letters tailored to job requirements",
        backstory=(
            "You are an expert career advisor and professional writer. "
            "You craft persuasive cover letters that highlight relevant experience "
            "and demonstrate genuine enthusiasm for positions, using the optimized resume "
            "and job requirements to create targeted narratives."
        ),
        llm=llm
    )