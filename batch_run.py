import datetime
import os
import json
from crew import create_crew
from llm.openai_llm import get_openai_llm
from tools.summary_viewer import print_summary_table
from tools.keyword_coverage import generate_keyword_coverage
from tools.explainability import generate_change_justifications
from tools.enhanced_evaluation import generate_match_explanation
from utils.execution_trace import ExecutionTracer

JOBS_DIR = "data/jobs"
RESUME_PATH = "data/resumes/base_resume.txt"
OUTPUT_DIR = "data/outputs"


def load_jobs():
    return [
        (file.replace(".txt", ""), open(os.path.join(JOBS_DIR, file), encoding="utf-8").read())
        for file in sorted(os.listdir(JOBS_DIR))
        if file.endswith(".txt")
    ]


def save_job_outputs(
    job_name,
    job_analysis_output,
    optimized_output,
    cover_letter_output,
    interview_prep_output,
    skill_gap_output,
    original_resume,
    tracer
):
    job_dir = os.path.join(OUTPUT_DIR, job_name)
    os.makedirs(job_dir, exist_ok=True)

    # Save optimized resume
    with open(os.path.join(job_dir, "optimized_resume.txt"), "w", encoding="utf-8") as f:
        f.write(optimized_output.optimized_resume_text)

    # Save cover letter
    with open(os.path.join(job_dir, "cover_letter.txt"), "w", encoding="utf-8") as f:
        f.write(cover_letter_output.cover_letter_text)

    # Save interview prep
    with open(os.path.join(job_dir, "interview_prep.txt"), "w", encoding="utf-8") as f:
        f.write("INTERVIEW PREPARATION\n")
        f.write("=" * 80 + "\n\n")
        for i, qa in enumerate(interview_prep_output.questions, 1):
            f.write(f"Q{i}: {qa.question}\n\n")
            f.write("Talking Points:\n")
            for point in qa.talking_points:
                f.write(f"  • {point}\n")
            f.write("\n" + "-" * 80 + "\n\n")

    # Save skill gap analysis
    with open(os.path.join(job_dir, "skill_gap_analysis.json"), "w", encoding="utf-8") as f:
        json.dump(skill_gap_output.model_dump(), f, indent=2)

    # Keyword coverage
    coverage = generate_keyword_coverage(
        original_resume,
        optimized_output.optimized_resume_text,
        job_analysis_output
    )
    with open(os.path.join(job_dir, "keyword_coverage.json"), "w", encoding="utf-8") as f:
        json.dump(coverage.model_dump(), f, indent=2)

    # Change justifications
    justifications = generate_change_justifications(
        original_resume,
        optimized_output.optimized_resume_text,
        optimized_output.added_keywords,
        optimized_output.removed_content,
        job_analysis_output
    )
    with open(os.path.join(job_dir, "change_justifications.json"), "w", encoding="utf-8") as f:
        json.dump(justifications.model_dump(), f, indent=2)

    # Enhanced evaluation
    evaluation = generate_match_explanation(
        optimized_output.match_score,
        coverage,
        optimized_output.added_keywords,
        job_analysis_output
    )
    with open(os.path.join(job_dir, "match_evaluation.json"), "w", encoding="utf-8") as f:
        json.dump(evaluation.model_dump(), f, indent=2)

    # Save metadata
    metadata = {
        "match_score": optimized_output.match_score,
        "added_keywords": optimized_output.added_keywords,
        "removed_content": optimized_output.removed_content,
        "keyword_coverage_improvement": coverage.coverage_gain_percentage,
        "missing_required_skills": skill_gap_output.missing_required_skills
    }

    with open(os.path.join(job_dir, "metadata.json"), "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=2)

    # Save execution trace
    tracer.save_trace(job_dir)


def run_batch():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    llm = get_openai_llm(model="gpt-4o-mini", temperature=0.2)

    with open(RESUME_PATH, encoding="utf-8") as f:
        base_resume = f.read()

    jobs = load_jobs()
    summary = []

    for job_name, job_text in jobs:
        print(f"Processing: {job_name}")

        tracer = ExecutionTracer(job_name=job_name)
        print(f"Run ID: {tracer.run_id}\n")

        crew = create_crew(llm, job_text, base_resume)
        task_names = [
            "Job Analysis",
            "Resume Optimization",
            "Cover Letter Generation",
            "Interview Preparation",
            "Skill Gap Analysis"
        ]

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

        job_analysis_output = result.tasks_output[0].pydantic
        optimized_output = result.tasks_output[1].pydantic
        cover_letter_output = result.tasks_output[2].pydantic
        interview_prep_output = result.tasks_output[3].pydantic
        skill_gap_output = result.tasks_output[4].pydantic

        save_job_outputs(
            job_name,
            job_analysis_output,
            optimized_output,
            cover_letter_output,
            interview_prep_output,
            skill_gap_output,
            base_resume,
            tracer
        )

        summary.append({
            "job": job_name,
            "match_score": optimized_output.match_score,
            "keywords_added": optimized_output.added_keywords,
            "missing_required_skills": len(skill_gap_output.missing_required_skills)
        })

    # Save overall summary
    with open(os.path.join(OUTPUT_DIR, "summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    return summary


# Entry point
if __name__ == "__main__":
    summary = run_batch()
    print_summary_table(summary)
