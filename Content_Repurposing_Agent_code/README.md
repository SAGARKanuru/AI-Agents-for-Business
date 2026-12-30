# AI Agents for Business, episode 7: Content Repurposing Agent

A Claude Code skill that turns one video transcript into three drafts: a LinkedIn post, an X thread and a
newsletter section. A plain Python checker (`check_posts.py`) checks the length limits, and flags any number
in a draft that isn't in the transcript, so invented statistics get caught before you post.

```
.claude/skills/repurpose/SKILL.md   the skill (Claude Code finds it automatically)
CLAUDE.md                            the job and the rules for this project
check_posts.py                       the checker, standard library only
input/episode6_transcript.txt        an example transcript (from episode 6)
example_output/                      the drafts from the video, which pass the checker
```

## Use it
1. Install Claude Code and sign in (it needs a paid Claude plan, such as Pro).
2. Open this folder in a terminal and run `claude`.
3. Put your transcript in `input/` and ask: `Use the repurpose skill on input/<your file>.txt`
4. Drafts are written to `output/<file name>/`. The skill runs the checker and fixes what it flags.

Run the checker yourself any time:
```
python check_posts.py output/<file name> input/<your file>.txt
```

## The honest limit
The checker only catches numbers. A made-up claim without a number passes, so always read the drafts
before you post them. Nothing is posted automatically.

In the video, the Claude Code session is recreated on screen; the skill, the drafts in `example_output/`
and the checker output are real.
