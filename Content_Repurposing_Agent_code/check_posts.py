"""Check repurposed posts: length limits, and every number must appear in the transcript."""
import re, sys
from pathlib import Path

def numbers(text):
    return set(re.findall(r"\d+(?:[.:]\d+)*", text.replace(",", "")))

def check(folder, transcript):
    source = numbers(Path(transcript).read_text())
    failed = 0
    for name in ["linkedin.md", "x_thread.md", "newsletter.md"]:
        text = (Path(folder) / name).read_text()
        issues = []
        if name == "linkedin.md" and len(text) > 1300:
            issues.append(f"{len(text)} characters, limit 1300")
        if name == "x_thread.md":
            posts = [p.strip() for p in text.split("---") if p.strip()]
            if not 4 <= len(posts) <= 7:
                issues.append(f"{len(posts)} posts, need 4 to 7")
            issues += [f"post {i} has {len(p)} characters" for i, p in enumerate(posts, 1) if len(p) > 280]
        if name == "newsletter.md":
            words = len(text.split())
            if not 250 <= words <= 350:
                issues.append(f"{words} words, need 250 to 350")
        invented = numbers(text) - source
        if invented:
            issues.append("not in the transcript: " + ", ".join(sorted(invented)))
        print(f"{name:<14}", "OK" if not issues else "!! " + "; ".join(issues))
        failed += bool(issues)
    return failed

if __name__ == "__main__":
    sys.exit(1 if check(sys.argv[1], sys.argv[2]) else 0)
