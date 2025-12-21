from crew import create_crew
import datetime
from llm.openai_llm import get_openai_llm
from tools.resume_diff import generate_resume_diff
from tools.diff_viewer import print_colored_diff
from tools.keyword_coverage import generate_keyword_coverage
from tools.explainability import generate_change_justifications
from tools.enhanced_evaluation import generate_match_explanation
from utils.execution_trace import ExecutionTracer
import os
import json

# Load local LLM
llm = get_openai_llm(model="gpt-4o-mini", temperature=0.2)

# Load data
with open("data/jobs/sample_job.txt") as f:
    job_text = f.read()

with open("data/resumes/sample_resume.txt") as f:
    original_resume = f.read()

# Initialize execution tracer
tracer = ExecutionTracer(job_name="sample_job")

# Run crew
print(f"\n Starting execution (Run ID: {tracer.run_id})\n")

crew = create_crew(llm, job_text, original_resume)
task_names = [
    "Job Analysis",
    "Resume Optimization",
    "Cover Letter Generation",
    "Interview Preparation",
    "Skill Gap Analysis"
]
# since crewAI does not expose execution hooks, we perform explicit task level logging around the crew execution
start_times = []
for agent, task_name in zip(crew.agents, task_names):
    start_times.append(
        tracer.log_agent_start(agent.role, task_name)
    )

result = crew.kickoff()

for log_entry, output in zip(start_times, result.tasks_output):
    tracer.log_agent_end(
        log_entry,
        output_summary=str(type(output.pydantic).__name__)
    )

tracer.metadata["prompt_version"] = "v1"
tracer.metadata["llm_model"] = "gpt-4o-mini"

# Extract outputs
job_analysis_output = result.tasks_output[0].pydantic
optimized_output = result.tasks_output[1].pydantic
cover_letter_output = result.tasks_output[2].pydantic
interview_prep_output = result.tasks_output[3].pydantic
skill_gap_output = result.tasks_output[4].pydantic

optimized_resume_text = optimized_output.optimized_resume_text

# Generate diff
diff = generate_resume_diff(original_resume, optimized_resume_text)
optimized_output.resume_diff = diff

# Display diff
print("RESUME CHANGES")
print_colored_diff(diff)

OUTPUT_DIR = "data/outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Save optimized resume
output_path = os.path.join(OUTPUT_DIR, "optimized_resume.txt")
with open(output_path, "w", encoding="utf-8") as f:
    f.write(optimized_resume_text)
print(f"\n Optimized resume saved to {output_path}")

# Save cover letter
cover_letter_path = os.path.join(OUTPUT_DIR, "cover_letter.txt")
with open(cover_letter_path, "w", encoding="utf-8") as f:
    f.write(cover_letter_output.cover_letter_text)
print(f" Cover letter saved to {cover_letter_path}")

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
print(f" Interview preparation saved to {interview_prep_path}")

# Save skill gap analysis
skill_gap_path = os.path.join(OUTPUT_DIR, "skill_gap_analysis.json")
with open(skill_gap_path, "w", encoding="utf-8") as f:
    json.dump(skill_gap_output.model_dump(), f, indent=2)
print(f" Skill gap analysis saved to {skill_gap_path}")

# Generate and save keyword coverage heatmap
coverage = generate_keyword_coverage(
    original_resume,
    optimized_resume_text,
    job_analysis_output
)
coverage_path = os.path.join(OUTPUT_DIR, "keyword_coverage.json")
with open(coverage_path, "w", encoding="utf-8") as f:
    json.dump(coverage.model_dump(), f, indent=2)
print(f" Keyword coverage heatmap saved to {coverage_path}")

# Generate and save change justifications
justifications = generate_change_justifications(
    original_resume,
    optimized_resume_text,
    optimized_output.added_keywords,
    optimized_output.removed_content,
    job_analysis_output
)
justifications_path = os.path.join(OUTPUT_DIR, "change_justifications.json")
with open(justifications_path, "w", encoding="utf-8") as f:
    json.dump(justifications.model_dump(), f, indent=2)
print(f" Change justifications saved to {justifications_path}")

# Generate and save enhanced evaluation
evaluation = generate_match_explanation(
    optimized_output.match_score,
    coverage,
    optimized_output.added_keywords,
    job_analysis_output
)
evaluation_path = os.path.join(OUTPUT_DIR, "match_evaluation.json")
with open(evaluation_path, "w", encoding="utf-8") as f:
    json.dump(evaluation.model_dump(), f, indent=2)
print(f" Match evaluation saved to {evaluation_path}")

# Save execution trace
trace_path = tracer.save_trace(OUTPUT_DIR)
print(f" Execution trace saved to {trace_path}")

print("SUMMARY")
print(f"\n Match Score: {optimized_output.match_score:.1f}%")
print(f"Keywords Added: {len(optimized_output.added_keywords)}")
print(f"Keyword Coverage Improvement: {coverage.coverage_gain_percentage:.1f}%")
print(f"Missing Required Skills: {len(skill_gap_output.missing_required_skills)}")
print(f"\n All outputs generated successfully!")