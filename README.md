# Career Agent Skills

[Português](README.pt-BR.md) · **English** · [Package checks](https://github.com/marcusviniciusf/career-agent-skills/actions) · [Apache-2.0](LICENSE)

**Find jobs by role, location and work arrangement. Tailor your CV to a verified opening.**

Two independent Markdown skills. Use either one in a compatible agent without Python, a terminal or a separate service. Instructions are in Brazilian Portuguese. You can request answers in English.

| I want to… | Skill | What I get |
|---|---|---|
| Find and verify jobs | [job-hunt](skills/job-hunt/SKILL.md) | Official links, hiring regions, salary evidence and coverage gaps |
| Tailor my CV or LinkedIn | [resume-ats-beater](skills/resume-ats-beater/SKILL.md) | Requirements mapped to experience, open questions and suggested wording |

## Start without a terminal

1. On GitHub, select **Code → Download ZIP** and unzip it.
2. Open the extracted folder in an agent with file access. For a permanent install, copy the desired folder under `skills/` into your agent’s skills directory, e.g. `~/.agents/skills/` for compatible clients. Keep the references together. Compare existing versions before replacing files.
3. Paste a prompt below. If the agent cannot find the skill, point it to the corresponding `SKILL.md`. Live searches need web access. You can try the CV example with just the text below.

> `br-rn-job-hunt` is now `job-hunt`. Install the new folder and update your prompts. To reproduce the previous search, specify Senior React Native, remote, Brazil.

## 1. Find openings in your field

```text
Use job-hunt. Find hybrid financial analyst roles in Lisbon with at most
two office days per week. Include existing openings.
Check employer pages and show the official link, office requirements,
qualifications and published salary. Separate unknowns and blocked sources.
```

**How decisions work · fictional examples**

| Posting | Decision | Why |
|---|---|---|
| Financial Analyst · Lisbon · 2 office days | Shortlist | Matches the requested arrangement and is open. |
| Financial Analyst · Lisbon · Hybrid | Check | Office frequency is missing. |
| Accountant · Lisbon · Hybrid | Adjacent | Different responsibilities. |
| Financial Analyst · Lisbon · 4 office days | Exclude | Exceeds the stated limit. |

**Change the search in one sentence**

- Healthcare — “Find on-site nursing jobs in Recife. Highlight shifts and registration requirements.”
- Design — “Find remote product designer jobs open to residents of Canada. Separate temporary contracts.”
- Engineering — “I live in Brazil. Find remote Senior React Native roles paying in USD. Verify eligible countries.”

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
Use job-hunt with yesterday’s list below. Recheck the official links.
Separate newly found, still open, changed, closed and unverified roles.
Do not classify a blocked page as closed. Return a table I can reuse tomorrow.
```

**Improve a LinkedIn headline**

```text
Use resume-ats-beater. Based on my experience below, draft two English
headlines for a marketing role. Focus one on acquisition and one on retention.
Explain what supports each phrase. Leave my historical job titles unchanged.
```

## What stays under your control

- A search covers accessible sources. A blocked page or a partial search leaves uncertainty. Keep a previous list for comparisons if your agent has no memory.
- Remove personal data before sharing examples. The skills do not publish profiles, send applications or create schedules. No screening score or interview is guaranteed.
- For batch collection from Ashby, Greenhouse and Lever, or a private history on disk, see [Job Hunt Engine](https://github.com/marcusviniciusf/job-hunt-engine). It is a separate, optional Python project.

---

The CV skill adapts [ft.ia.br](https://github.com/fabricioctelles/skills/tree/77a2bb55dcf9e3f7ddc2a2388f27cfd963107da3/skills/resume-ats-beater) · [Credits](NOTICE) · [Contributor guide](AGENTS.md)
