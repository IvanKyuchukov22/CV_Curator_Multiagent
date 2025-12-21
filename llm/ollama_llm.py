from crewai import LLM

def get_ollama_llm(
    model: str = "gpt-4o-mini",
    temperature: float = 0.2,
):
    return LLM(
        model=model,
        temperature=temperature
    )
