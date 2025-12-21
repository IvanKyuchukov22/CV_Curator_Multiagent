from crew import create_crew
from llm.ollama_llm import get_ollama_llm
from tools.resume_diff import generate_resume_diff
from tools.diff_viewer import print_colored_diff
import os

# Load local LLM
llm = get_ollama_llm(model="gpt-4o-mini", temperature=0.2)

# Load data
with open("data/jobs/sample_job.txt") as f:
    job_text = f.read()

with open("data/resumes/sample_resume.txt") as f:
    original_resume = f.read()

# Run crew
crew = create_crew(llm, job_text, original_resume)
result = crew.kickoff()

# Extract outputs
optimized_output = result.tasks_output[1].pydantic
cover_letter_output = result.tasks_output[2].pydantic
interview_prep_output = result.tasks_output[3].pydantic

optimized_resume_text = optimized_output.optimized_resume_text

# Generate diff
diff = generate_resume_diff(original_resume, optimized_resume_text)
optimized_output.resume_diff = diff

# Display diff
print_colored_diff(diff)

OUTPUT_DIR = "data/outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Save optimized resume
output_path = os.path.join(OUTPUT_DIR, "optimized_resume.txt")
with open(output_path, "w", encoding="utf-8") as f:
    f.write(optimized_resume_text)
print(f"Optimized resume saved to {output_path}")

# Save cover letter
cover_letter_path = os.path.join(OUTPUT_DIR, "cover_letter.txt")
with open(cover_letter_path, "w", encoding="utf-8") as f:
    f.write(cover_letter_output.cover_letter_text)
print(f"Cover letter saved to {cover_letter_path}")

# Save interview prep
interview_prep_path = os.path.join(OUTPUT_DIR, "interview_prep.txt")
with open(interview_prep_path, "w", encoding="utf-8") as f:
    f.write("INTERVIEW PREPARATION\n")
    f.write("=" * 80 + "\n\n")
    for i, qa in enumerate(interview_prep_output.questions, 1):
        f.write(f"Q{i}: {qa.question}\n\n")
        f.write("Talking Points:\n")
        for point in qa.talking_points:
            f.write(f"  • {point}\n")
        f.write("\n" + "-" * 80 + "\n\n")
print(f"Interview preparation saved to {interview_prep_path}")

print("\nAll outputs generated successfully!")