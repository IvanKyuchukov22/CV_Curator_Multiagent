from crewai import LLM

def get_ollama_llm(
    model: str = "mistral",
    temperature: float = 0.2
):
    return LLM(
        model=f"ollama/{model}",
        temperature=temperature
    )
