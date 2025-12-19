import os
import json
from crew import create_crew
from llm.ollama_llm import get_ollama_llm
from tools.summary_viewer import print_summary_table

JOBS_DIR = "data/jobs"
RESUME_PATH = "data/resumes/base_resume.txt"
OUTPUT_DIR = "data/outputs"


def load_jobs():
    return [
        (file.replace(".txt", ""), open(os.path.join(JOBS_DIR, file), encoding="utf-8").read())
        for file in sorted(os.listdir(JOBS_DIR))
        if file.endswith(".txt")
    ]


def save_job_outputs(job_name, optimized_output):
    job_dir = os.path.join(OUTPUT_DIR, job_name)
    os.makedirs(job_dir, exist_ok=True)

    # Save optimized resume
    with open(os.path.join(job_dir, "optimized_resume.txt"), "w", encoding="utf-8") as f:
        f.write(optimized_output.optimized_resume_text)

    # Save metadata
    metadata = {
        "match_score": optimized_output.match_score,
        "added_keywords": optimized_output.added_keywords,
        "removed_content": optimized_output.removed_content
    }

    with open(os.path.join(job_dir, "metadata.json"), "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=2)


def run_batch():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    llm = get_ollama_llm(model="mistral", temperature=0.2)

    with open(RESUME_PATH, encoding="utf-8") as f:
        base_resume = f.read()

    jobs = load_jobs()
    summary = []

    for job_name, job_text in jobs:
        print(f"\n=== Processing {job_name} ===")

        crew = create_crew(llm, job_text, base_resume)
        result = crew.kickoff()

        optimized_output = result.tasks_output[1].pydantic

        save_job_outputs(job_name, optimized_output)

        summary.append({
            "job": job_name,
            "match_score": optimized_output.match_score,
            "keywords_added": optimized_output.added_keywords
        })

    # Save overall summary
    with open(os.path.join(OUTPUT_DIR, "summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    return summary


#Entry point
if __name__ == "__main__":
    summary = run_batch()
    print_summary_table(summary)
