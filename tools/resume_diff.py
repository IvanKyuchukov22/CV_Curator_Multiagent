import difflib


def generate_resume_diff(original: str, optimized: str):
    return list(
        difflib.unified_diff(
            original.splitlines(),
            optimized.splitlines(),
            fromfile="Original Resume",
            tofile="Optimized Resume",
            lineterm=""
        )
    )
