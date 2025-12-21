from crewai import LLM

def get_openai_llm(
    model: str = "gpt-4o-mini",
    temperature: float = 0.2,
):
    return LLM(
        model=model,
        temperature=temperature
    )
