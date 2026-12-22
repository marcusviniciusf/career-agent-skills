# Career Agent Skills

[Português](README.pt-BR.md) · **English** · [Package checks](https://github.com/marcusviniciusf/career-agent-skills/actions) · [Apache-2.0](LICENSE)

**Find remote React Native jobs open to people in Brazil. Turn a verified posting into a CV tailored to the role.**

Two independent Markdown skills. Use either one in a compatible agent without Python, a terminal or a separate service. Instructions are in Brazilian Portuguese. You can request answers in English.

| I want to… | Skill | What I get |
|---|---|---|
| Find and verify jobs | [br-rn-job-hunt](skills/br-rn-job-hunt/SKILL.md) | Official links, hiring regions, salary evidence and coverage gaps |
| Tailor my CV or LinkedIn | [resume-ats-beater](skills/resume-ats-beater/SKILL.md) | Requirements mapped to experience, open questions and suggested wording |

## Start without a terminal

1. On GitHub, select **Code → Download ZIP** and unzip it.
2. Open the extracted folder in an agent with file access. For a permanent install, copy the desired folder under `skills/` into your agent’s skills directory, e.g. `~/.agents/skills/` for compatible clients. Keep the references together. Compare existing versions before replacing files.
3. Paste a prompt below. If the agent cannot find the skill, point it to the corresponding `SKILL.md`. Live searches need web access. You can try the CV example with just the text below.

## 1. Find all matching openings, including older ones

```text
Use br-rn-job-hunt. I live in Brazil and want a remote Senior React Native role.
Include all verified openings you find, even ones from earlier searches.
Check employer sites, LinkedIn Jobs, public posts on LinkedIn and X, and remote job boards.
For each role, show the official link, the wording that covers Brazil and any applicable pay range.
Separate unclear locations and adjacent roles. Tell me which channels were blocked.
```

**How the decision works · fictional examples**

| Posting | Decision | Why |
|---|---|---|
| Senior React Native · Remote in Brazil | Shortlist | Brazil is named and applications are open. |
| Senior React Native · Remote | Check location | The hiring region is missing. |
| Senior Mobile · LATAM · Swift only | Adjacent role | The role requires native iOS development. |
| Senior React Native · Worldwide · US residents only | Exclude | US residency is mandatory. |

## 2. Tailor a CV with evidence

Try this self-contained example, then substitute a verified posting and a redacted CV excerpt.

```text
Use resume-ats-beater. Compare the job, CV and LinkedIn excerpt.
Rewrite only the CV bullet in English. List questions outside the draft.

Job — Remote in Brazil. Requires React Native, Swift and four years in mobile.
CV — Example Labs, Mobile Engineer, 2022–2024. Worked on offline sync
for a React Native delivery app.
LinkedIn — Example Labs, Mobile Developer, 2023–2024.
```

**Suggested bullet**

> Contributed to offline synchronization for a React Native delivery app.

React Native is supported. Swift and four years of mobile experience still need evidence. Confirm the start year before aligning the two profiles. See the [review checklist](examples/resume.md).

## 3. Continue the conversation

**From a shortlist to an application**

```text
Take the first verified role from the last search and use resume-ats-beater
with my attached CV. Map mandatory requirements to actual projects.
Give me the three highest-impact edits and rewrite my summary in English.
Keep any unsupported claims out of the draft. Do not submit anything.
```

**Recheck yesterday’s results**

```text
Use br-rn-job-hunt with yesterday’s list below. Recheck the official links.
Separate newly found, still open, changed, closed and unverified roles.
Do not classify a blocked page as closed. Return a table I can reuse tomorrow.
```

**Improve a LinkedIn headline**

```text
Use resume-ats-beater. Based on my experience below, draft two English
headlines for a senior mobile role. Focus one on product and one on releases.
Explain what supports each phrase. Leave my historical job titles unchanged.
```

## What stays under your control

- A search covers accessible sources. A blocked page or a partial search leaves uncertainty. Keep a previous list for comparisons if your agent has no memory.
- Remove personal data before sharing examples. The skills do not publish profiles, send applications or create schedules. No screening score or interview is guaranteed.
- For batch collection from Ashby, Greenhouse and Lever, or a private history on disk, see [Job Hunt Engine](https://github.com/marcusviniciusf/job-hunt-engine). It is a separate, optional Python project.

---

The CV skill adapts [ft.ia.br](https://github.com/fabricioctelles/skills/tree/77a2bb55dcf9e3f7ddc2a2388f27cfd963107da3/skills/resume-ats-beater) · [Credits](NOTICE) · [Contributor guide](AGENTS.md)
