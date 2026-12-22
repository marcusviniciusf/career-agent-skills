# ![Career Agent Skills](docs/header.svg)

<p align="center">
  <strong>English</strong> · <a href="README.pt-BR.md">Português</a> &nbsp; · &nbsp; Markdown &nbsp; · &nbsp; <a href="LICENSE">Apache 2.0</a>
</p>
<p align="center">
  <a href="#quick-start">Quick start</a> &nbsp; · &nbsp; <a href="#search">Search</a> &nbsp; · &nbsp; <a href="#resume">Resume</a> &nbsp; · &nbsp; <a href="#more-examples">More examples</a>
</p>

**Find jobs that meet your constraints. Show exactly how your experience fits.**

A skill is a set of instructions your AI agent can follow. Choose either folder below or use both in the same conversation. No terminal, Python or API key is required by the skills.

| Skill | Give the agent | Ask for |
|---|---|---|
| [`job-hunt`](skills/job-hunt/SKILL.md) | Role, location and deal-breakers | Verified links, open questions and reasons to skip a role |
| [`resume-ats-beater`](skills/resume-ats-beater/SKILL.md) | A job description and a CV or LinkedIn excerpt | Evidence for each requirement and a targeted rewrite |

## Quick start

Install both skills globally with the [Skills CLI](https://skills.sh/docs/cli). Requires Node.js and npm.

```sh
npx skills add marcusviniciusf/career-agent-skills -g
```

To install just one skill, select it by name. Replace `job-hunt` with `resume-ats-beater` for the CV skill.

```sh
npx skills add marcusviniciusf/career-agent-skills --skill job-hunt -g
```

### Manual installation

1. **Download** the [ZIP archive](https://github.com/marcusviniciusf/career-agent-skills/archive/refs/heads/main.zip) and unzip it.
2. **Open** the folder in an agent that can read local files. Point it to `skills/job-hunt/SKILL.md` or `skills/resume-ats-beater/SKILL.md`.
3. **Copy** a prompt below. Live searches require web access. The résumé example works with the supplied text alone. The instructions are in Brazilian Portuguese, and you can request output in another language.

<details>
<summary><strong>Install once</strong></summary>

If your agent reads `~/.agents/skills/`, copy the entire folder for each skill you want into that directory. Other clients may use a different location. Preserve `references/` and compare existing files before replacing them.

```text
~/.agents/skills/
├── job-hunt/
│   ├── SKILL.md
│   └── references/
└── resume-ats-beater/
    ├── SKILL.md
    └── references/
```

</details>

## Search

Start with one constraint that changes your decision. In this example, “hybrid” leaves a key question unanswered.

```text
Use job-hunt. Find financial analyst jobs in Lisbon.
I can go to the office up to two days a week. Include older openings
that still accept applications. Check each employer’s careers page.
Show the official link, office days, salary if published and any doubts.
List the sources you could not check.
```

**Example decisions using fictional postings**

| Employer wording | Decision | Reason |
|---|---|---|
| “Lisbon, Tuesdays and Thursdays on site” | **Shortlist** | Two days, applications open. |
| “Hybrid, Lisbon” | **Confirm** | Ask how often the team meets. |
| “Four days at our Lisbon office” | **Exclude** | Exceeds your limit. |

> [!TIP]
> For a repeat search, paste your last table and ask for new, changed, still open, closed and unverified roles. A blocked page leaves the status unverified.

## Resume

Continue with a shortlisted role or try this fictional case. A hiring system may look for specific terms, but a missing keyword alone cannot establish a skill gap.

```text
Use resume-ats-beater. Compare these three excerpts.
Rewrite only the CV bullet in English. Keep questions outside the draft.

Job — Financial Analyst. Monthly reporting, Excel and Power BI.
CV — Example Labs, 2022–2024. Helped prepare monthly sales reports
in Excel for regional managers.
LinkedIn — Example Labs, 2023–2024.
```

**Suggested CV bullet**

> Helped prepare monthly sales reports in Excel for regional managers.

**Supported** — Excel and monthly reporting. **Confirm** — Power BI experience and whether the role started in 2022 or 2023. The draft preserves the contributor role. [Try a mobile engineering example](examples/resume.md).

## More examples

<details>
<summary><strong>Find nursing shifts in Recife</strong></summary>

```text
Use job-hunt. Find on-site nursing jobs in Recife.
Highlight shifts and required professional registrations.
```

</details>

<details>
<summary><strong>Check whether a remote job accepts your location</strong></summary>

```text
Use job-hunt. Find remote product designer roles open to residents
of Canada. Quote the location requirement. Separate contract work.
```

</details>

<details>
<summary><strong>Find React Native roles paid in USD</strong></summary>

```text
Use job-hunt. I live in Brazil and want remote Senior React Native roles.
Verify eligibility and separate confirmed USD pay from undisclosed pay.
```

</details>

<details>
<summary><strong>Use both skills for one application</strong></summary>

```text
Use job-hunt to recheck the first opening on my list.
If it is open, use resume-ats-beater with the attached CV.
Map requirements to projects and draft my summary in English.
```

</details>

<details>
<summary><strong>Rewrite a LinkedIn headline</strong></summary>

```text
Use resume-ats-beater. Based on my experience below, propose two
marketing headlines, one for acquisition and one for retention.
Explain the evidence for each. Preserve my historical titles.
```

</details>

## Privacy and limits

Remove contact details and confidential information before sharing. Check which files your agent can access. You control applications, profile edits and scheduling. The skills cannot guarantee a screening score or interview.

**Need batch collection or history on disk?** See the optional [Job Hunt Engine](https://github.com/marcusviniciusf/job-hunt-engine).

---

CV skill adapted from [ft.ia.br](https://github.com/fabricioctelles/skills/tree/77a2bb55dcf9e3f7ddc2a2388f27cfd963107da3/skills/resume-ats-beater) · [Credits](NOTICE) · [Contributing](AGENTS.md) · [CI](https://github.com/marcusviniciusf/career-agent-skills/actions)
