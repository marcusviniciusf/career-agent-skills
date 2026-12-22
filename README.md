# Career Agent Skills

[Português](README.pt-BR.md) · Public beta · Apache-2.0

Find React Native roles open to people working from Brazil and tailor your application using evidence you can defend in an interview. The agent instructions are in Brazilian Portuguese. Ask for output in English if needed.

| Skill | Try asking | What you get |
|---|---|---|
| [br-rn-job-hunt](skills/br-rn-job-hunt/SKILL.md) | “Find remote senior React Native roles I can do from Brazil. Include existing openings.” | Official links, evidence of location eligibility, adjacent roles and gaps in coverage. |
| [resume-ats-beater](skills/resume-ats-beater/SKILL.md) | “Compare my CV with this job. Rewrite only my summary.” | Supported qualifications, open questions and a draft without invented experience. |

## Try it offline

Use Python 3.11+ and Git. No API keys or Python packages are needed for these checks.

```sh
git clone https://github.com/marcusviniciusf/career-agent-skills.git
cd career-agent-skills
python3 -B -m unittest discover -s skills/br-rn-job-hunt/tests
python3 -B examples/check.py
```

A job board lists an opening, but the application form says it closed. Try this fictional example from the repository root.

```sh
python3 -B skills/br-rn-job-hunt/scripts/review_jobs.py --input skills/br-rn-job-hunt/examples/review.json --history work/demo.json
```

The first run prints `baseline`. Open `work/demo.json` to see one `pending` role with both reports. Running it again prints `repeated`. The ledger records changes. It never sends alerts. Try the [CV example](examples/resume.md) to check how your agent handles missing evidence.

## Install

For a client that reads `~/.agents/skills`, copy the desired directory from `skills/`. Keep the folder name and its contents together. If a folder already exists, compare it first to avoid overwriting customizations. Reopen the client and request the skill by name. Alternatively, open this checkout in your agent and point it to the relevant SKILL.md.

## Search with real sources

A web-enabled agent can follow the research instructions. The Python scripts also run independently. Keep all output private.

1. Copy [sources.json](skills/br-rn-job-hunt/examples/sources.json) to `work/sources.json` after creating `work/`. Replace the fictional manual entry with confirmed job boards following the [ATS guide](skills/br-rn-job-hunt/references/ats.md). Manual sources remain explicitly unqueried.
2. Run `python3 skills/br-rn-job-hunt/scripts/collect_ats.py --sources work/sources.json --output work/snapshot.json` for Ashby, Lever and Greenhouse. Use `python3 skills/br-rn-job-hunt/scripts/discover_public.py --output work/discovery.json` for leads from public job feeds. Respect each provider’s terms and limits.
3. Check each posting and hiring location against the official source. LinkedIn and X searches require separate web access. The scripts do not sign in or crawl those networks. Record verified observations using the [review example](skills/br-rn-job-hunt/examples/review.json) and [monitoring guide](skills/br-rn-job-hunt/references/monitoring.md). Raw snapshots are not review inputs.

A partial scan cannot establish that no jobs exist. Scheduling, notifications and applications are outside this package. Keep CVs, contact details, credentials and real job histories out of commits. Review what your agent sends to its provider.

## Credits

The CV skill adapts [ft.ia.br’s original work](https://github.com/fabricioctelles/skills/tree/main/skills/resume-ats-beater). See [NOTICE](NOTICE) for changes and [LICENSE](LICENSE) for Apache 2.0 terms. [Contributor guide](AGENTS.md).
