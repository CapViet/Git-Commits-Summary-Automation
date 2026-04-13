from collections import defaultdict

def format_standup(commits):
    grouped_by_date = defaultdict(lambda: {
        "Features": [],
        "Fixes": [],
        "Docs": [],
        "Other": []
    })

    for commit in commits:
        date = commit["date"]
        category = classify_commit(commit)
        grouped_by_date[date][category].append(commit["message"])

    previous = []

    for date, categories in grouped_by_date.items():
        previous.append(f"{date}:")
        for category, items in categories.items():
            if items:
                previous.append(f"  {category}:")
                for msg in items:
                    previous.append(f"    - {msg}")

    if not previous:
        previous = ["No commits found"]

    return {
        "Previous Commits": [commit_summary(commits)] + previous,
        "Current Focus": [
            "Continue current tasks",
            "Address pending issues"
        ],
        "Blockers": ["None"]
    }

def standup_to_text(standup: dict) -> str:
    lines = []
    for section, items in standup.items():
        lines.append(f"{section}:")
        for item in items:
            lines.append(f"- {item}")
        lines.append("")
    return "\n".join(lines)

def classify_commit(commit: dict) -> str:
    msg_lower = commit["message"].lower()

    if msg_lower.startswith(("fix", "bug")):
        return "Fixes"
    if msg_lower.startswith(("add", "feat", "feature")):
        return "Features"
    if "doc" in msg_lower or "readme" in msg_lower:
        return "Docs"
    return "Other"

def commit_summary(commits):
    count = len(commits)
    if count == 0:
        return "No commits made"
    return f"{count} commits made"

def branch_note(branch):
    if branch not in ("main", "master"):
        return f"Work is in progress on branch `{branch}`"
    return None
