# Teaching and Learning Skills

A collection of [Claude skills](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview) for teaching and learning work: course design, syllabus review, assessment, and related tasks. More skills will be added over time.

## Skills

| Skill | What it does |
|---|---|
| [brown-ccc-syllabus-check](skills/brown-ccc-syllabus-check/SKILL.md) | Checks a Brown undergraduate syllabus against the College Curriculum Council (CCC) requirements, including the 180-hour workload rule, then interviews the instructor and drafts a compliant revision. |

## Installing a skill

Each skill is a folder under `skills/` with a `SKILL.md` file.

**Claude Code:** copy the skill folder into your skills directory.

```bash
git clone https://github.com/tkalaitz/teaching-and-learning-skills.git
cp -R teaching-and-learning-skills/skills/brown-ccc-syllabus-check ~/.claude/skills/
```

**Claude.ai / Claude desktop:** zip the skill folder and upload it under Settings → Capabilities → Skills.

## Adding a skill

1. Create `skills/<skill-name>/SKILL.md` with `name` and `description` frontmatter. Put any scripts or reference files in the same folder.
2. Add a row to the table above.
