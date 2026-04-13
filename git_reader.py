import subprocess
from datetime import datetime, timedelta


def get_recent_commits(hours=24):
    since_time = (
        datetime.now() - timedelta(hours=hours)
    ).strftime("%Y-%m-%d %H:%M:%S")

    command = [
        "git",
        "log",
        f"--since={since_time}",
        "--pretty=format:%ct|%ad|%s",
        "--date=short"
    ]

    try:
        result = subprocess.check_output(command, stderr=subprocess.DEVNULL)
        commits = []

        for line in result.decode("utf-8").split("\n"):
            if "|" in line:
                ts, date, msg = line.split("|", 2)
                commits.append({
                    "timestamp": int(ts),
                    "date": date,
                    "message": msg
                })

        # Oldest → newest (guaranteed)
        commits.sort(key=lambda c: c["timestamp"])
        return commits

    except Exception as e:
        print("Git error:", e)
        return []


def get_current_branch():
    try:
        result = subprocess.check_output(
            ["git", "branch", "--show-current"],
            stderr=subprocess.DEVNULL
        )
        return result.decode("utf-8").strip()
    except Exception:
        return "unknown"
