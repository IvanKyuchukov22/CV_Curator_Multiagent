from agents.base_agents import create_base_agent

def skill_gap_agent(llm):
    return create_base_agent(
        role="Skill Gap & Learning Roadmap Agent",
        goal="Identify missing skills and create actionable learning roadmaps",
        backstory=(
            "You are an expert career development advisor and learning strategist. "
            "You analyze job requirements against candidate qualifications to identify "
            "skill gaps, then create structured, realistic learning roadmaps with "
            "concrete project ideas and timelines. You prioritize high-impact skills "
            "and ensure recommendations are achievable within 3-6 months."
        ),
        llm=llm
    )