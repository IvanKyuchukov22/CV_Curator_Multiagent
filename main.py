from crew import create_crew
from llm.ollama_llm import get_ollama_llm
from tools.resume_diff import generate_resume_diff
from tools.diff_viewer import print_colored_diff
import os

# Load local LLM
llm = get_ollama_llm(model="mistral", temperature=0.2)

# Load data
with open("data/jobs/sample_job.txt") as f:
    job_text = f.read()

with open("data/resumes/sample_resume.txt") as f:
    original_resume = f.read()

# Run crew
crew = create_crew(llm, job_text, original_resume)
result = crew.kickoff()

# Extract optimized resume output
optimized_output = result.tasks_output[1].pydantic

optimized_resume_text = optimized_output.optimized_resume_text

# Generate diff
diff = generate_resume_diff(original_resume, optimized_resume_text)
optimized_output.resume_diff = diff

# Display diff
print_colored_diff(diff)

OUTPUT_DIR = "data/outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

output_path = os.path.join(OUTPUT_DIR, "optimized_resume.txt")

with open(output_path, "w", encoding="utf-8") as f:
    f.write(optimized_resume_text)

print(f"Optimized resume saved to {output_path}")