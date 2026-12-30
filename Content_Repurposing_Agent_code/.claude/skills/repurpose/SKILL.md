---
name: repurpose
description: Turn a video transcript into a LinkedIn post, an X thread and a newsletter section. Use when the user asks to repurpose a video, a transcript or a talk into social posts.
---

# Repurpose a video transcript

1. Read the transcript the user names (in `input/`). Note the main promise, the steps,
   the one surprising moment, and every number exactly as it is written.
2. Write three files to `output/<transcript name>/`:
   - `linkedin.md`: hook line, then 4 to 8 short lines, at most 1,300 characters.
   - `x_thread.md`: 4 to 7 posts separated by `---`, each at most 280 characters.
     Post 1 is the hook. The last post is the call to action.
   - `newsletter.md`: a headline, then 250 to 350 words.
3. Use only facts, numbers and names from the transcript. If a number is written
   as a word in the transcript, write it as a word too.
4. Plain, practical voice. No hype words.
5. End every file with: Watch the full video: [VIDEO LINK]
6. Run `python check_posts.py output/<transcript name> input/<transcript file>`.
   Fix every problem it reports, then run it again until all three files are OK.
