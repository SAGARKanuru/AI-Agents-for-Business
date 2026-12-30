# Content repurposing agent

We are building a Claude Code skill that turns one video transcript into ready-to-post content.

## The job
- Input: a transcript in `input/` (plain text, one sentence per line).
- Output, written to `output/<transcript name>/`:
  - `linkedin.md`: one LinkedIn post, at most 1,300 characters, with a strong first line.
  - `x_thread.md`: an X thread of 4 to 7 posts, each at most 280 characters, separated by `---`.
  - `newsletter.md`: one newsletter section of 250 to 350 words, with a headline.

## Rules
- Use only facts, numbers and names that are in the transcript. Never invent statistics, quotes or results.
- Keep the creator's voice: plain, practical, no hype words like "game-changer" or "revolutionary".
- Every post ends with the same call to action: watch the full video (link placeholder: `[VIDEO LINK]`).
- The skill lives in `.claude/skills/repurpose/SKILL.md`.
- Also write `check_posts.py` (plain Python, standard library only). It checks the length limits above, and that
  every number in the posts also appears in the transcript. It prints OK or a clear problem for each file.
- After writing posts, always run `check_posts.py` and fix anything it flags.
