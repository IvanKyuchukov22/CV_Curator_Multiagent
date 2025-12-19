from crewai import Agent

def create_base_agent(
    role: str,
    goal: str,
    backstory: str,
    llm,
    verbose: bool = True
):
    return Agent(
        role=role,
        goal=goal,
        backstory=backstory,
        llm=llm,
        verbose=verbose,
        allow_delegation=False
    )
