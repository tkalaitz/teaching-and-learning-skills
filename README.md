# Teaching and Learning Skills

A collection of [Claude skills](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview) for teaching and learning work: course design, syllabus review, assessment, and related tasks. More skills will be added over time.

## Skills

| Skill | What it does |
|---|---|
| [brown-ccc-syllabus-check](skills/brown-ccc-syllabus-check/SKILL.md) | Checks a Brown undergraduate syllabus against the College Curriculum Council (CCC) requirements, including the 180-hour workload rule, then interviews the instructor and drafts a compliant revision. |
| [accessible-readings](skills/accessible-readings/SKILL.md) | Turns an assigned reading (digital PDF, scan, retyped copy or web page) into an accessible tagged PDF with bookmarks and printed page numbers, then uploads it to Canvas and links it on the Reading List, weekly pages and modules. |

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

## License

The skills in this repository are © Theodore Kalaitzidis and licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You may share and adapt them for any purpose, including commercially, as long as you give credit, link to the license, and say if you made changes. The full text is in [LICENSE](LICENSE).

Institutional text quoted inside a skill (for example, Brown University's standard accessibility statement) belongs to its owner and is not covered by this license.
