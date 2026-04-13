from git_reader import get_recent_commits, get_current_branch
from standup_formatter import branch_note, format_standup, standup_to_text
import argparse

USE_AI = True  # toggle 

# def print_standup(standup):
#     for section, items in standup.items():
#         print(f"{section}:")
#         for item in items:
#             print(f"- {item}")
#         print()

def export_markdown(text: str, filename="standup.md"):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    parser = argparse.ArgumentParser(description="Daily Standup Generator")
    parser.add_argument("--hours", type=int, default=24, help="Lookback window in hours")
    args = parser.parse_args()

    branch = get_current_branch()
    commits = get_recent_commits(hours=args.hours)
    standup = format_standup(commits)

    note = branch_note(branch)
    if note:
        standup["Blockers"].append(note)

    print(f"\nBranch: {branch}\n")
    text = standup_to_text(standup)

    if USE_AI:
        try:
            from ai_enhancer import enhance_standup
            text = enhance_standup(text)
            print("AI enhancement active\n")
        except Exception as e:
            print("AI enhancement failed, using raw standup.")
            print(f"Reason: {e}\n")

    export_markdown(text)
    print(text)
    
if __name__ == "__main__":
    main()
