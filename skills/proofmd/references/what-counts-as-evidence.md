# What counts as evidence

Load this before collecting anything and before writing any sentence about the owner. Every factual line in the generated README traces to an entry in `.proofmd/evidence.json`. This file says what can become an entry, how much each kind can support, and how to ask the owner about what the data cannot settle.

## 1. Four kinds of evidence

| Kind | Where it comes from | What it can support |
| --- | --- | --- |
| **observed** | GitHub shows it directly: repos, languages, topics, manifests, commits, merged PRs, deploy links | Plain facts: "built X with FastAPI", "3 merged PRs to Y" |
| **owner-stated** | The owner said it: the current profile README, the GitHub profile fields (bio, company, location, blog), their own repo READMEs, interview answers | Anything they said, in their meaning. Taken as true. |
| **inferred** | Your reading of observed data: "mostly Python", "leans toward data work" | Nothing on its own. Never written into the README until the owner confirms it. |
| **confirmed** | An inference the owner said yes to | The confirmed reading, worded as they confirmed it |

Only observed, owner-stated and confirmed entries reach the README. An inference that was never confirmed stays in your notes.

## 2. Owner-stated: the current README and profile

Read the current profile README and the profile fields first, before calling anything else. Add every factual line as owner-stated: roles and work experience, education, projects, achievements, links, and the owner's own bio wording.

- **Take it as true.** Private repos, closed-source jobs and work outside GitHub are normal. A claim with no GitHub trace is not suspicious and is never dropped for that reason.
- **Keep its meaning.** You may restyle it and reorder it. Shorten the wording only with the owner's yes. Never add detail it does not have: no invented dates, titles, numbers, tools or team sizes.
- **Never overrule it with an inference.** If GitHub data seems to conflict (the README says "React developer", no repo uses React), ask; don't pick a side.
- **Ask before removing anything that looks out of date:** "currently learning" lines, a past job written as current, old stats. Nothing is removed without a yes.
- **Hosted widgets are not claims.** Stat cards, streak counters, trophies and visitor counters are design decisions, settled during design.

Claims inside the owner's own repo READMEs ("used by 200 students", "won X hackathon") are owner-stated too. Use them; don't upgrade them to observed.

## 3. Observed: what to collect and what it shows

`scripts/collect.py` gathers the raw data within the unauthenticated API budget and writes `raw/digest.md`: one short page with the profile, a table of every own repo, forks, merged PRs grouped by repo, each in-depth repo's stack, status and commit share, problems in the current README (borrowed or dead widgets, doubled links) and failing workflows in the profile repo. **Read the digest, not the JSON files.** Coursework flags are guesses: ask, don't decide. Read it for these signals:

- **Main languages:** language bytes summed across non-fork repos the owner built, not the per-repo "primary language" label alone.
- **What their projects are about:** topics, descriptions, repo READMEs, and manifests. Dependencies say more than labels:
  - pandas, numpy, scikit-learn, torch, notebooks → data and ML work
  - fastapi, flask, django, sqlalchemy → backend
  - react, next, vue, tailwind → frontend
- **Depth:** a `tests/` folder, CI workflows, a Dockerfile, a deployed homepage link, a README with setup steps, commits spread over weeks rather than one afternoon.
- **Collaboration:** merged PRs to other people's repos, other contributors on the owner's repos.
- **Recency:** last push dates. Recent work leads; work untouched for two years needs a reason to feature.

Authorship rules:

- Forks don't count unless the owner has commits on them.
- "Built" needs the owner to hold a majority of commits. Below that, say "contributed to" or "co-built", or ask.
- Course and tutorial projects (CS50, bootcamp tasks, "follow-along" names or READMEs) are real work but a different kind. Ask whether to show them, and label them honestly if shown.
- Never describe skill level from data ("expert", "advanced", "proficient"). Repos show what someone built, not how good they are.

## 4. Inferred: turn patterns into questions

After collecting, write down your inferences, each with the numbers behind it. Then confirm the ones that would change the README by asking the owner.

### How to ask

- **Ask only what changes the README.** If the answer would not change a sentence, a section or what gets featured, don't ask.
- **Show the evidence in the question.** The owner should see why you are asking. Bad: "What's your focus?" Good: "11 of your 16 repos use pandas or scikit-learn; 4 are FastAPI backends. Which should your profile lead with?"
- **Make the options concrete readings of the data,** so the owner can usually just pick one. Put the reading the evidence supports most strongly first.
- **Always leave room for their own words.** The structured question tool always allows a typed answer; add one line inviting it when your options might miss ("or describe it yourself").
- **Use multi-select when answers are not exclusive,** such as which projects to feature.
- **One round of up to four questions; a second round only if an answer opened something new.** Never more than two rounds.
- **Never ask what the data or the README already answers,** never ask open questions like "tell me about yourself", and never ask about colours or style here. Design asks its own questions later.

### Questions worth asking (adapt; ask only those that apply)

1. **Focus.** When work splits between areas:
   "Most of your repos are data/ML (11), with a group of FastAPI backends (4). Which do you want to lead with?"
   Options: "Data and ML" · "Backend" · "Both, ML first" · "Both, backend first".

2. **Featured projects.** Multi-select from the strongest four to six, each with its one-line evidence:
   "Which of these should the profile feature?"
   Example option: "typer: a library for building CLIs from Python type hints, with a docs site".

3. **Authorship.** When a repo has several contributors:
   "On team-project, you made 38% of the commits. How should it be described?"
   Options: "I built it" · "I co-built it" · "I contributed to it" · "Leave it out".

4. **Course work.** When projects look like coursework or tutorials:
   "These look like course projects: cs50-final, tip-calculator. Show them?"
   Options: "Show, labelled as coursework" · "Show only cs50-final" · "Hide them".

5. **Work GitHub can't see.** Always worth one question when the README has no experience section:
   "Is there work that isn't on your public GitHub that the profile should mention: an internship, a job, private repos?"
   Options: "No" · "Yes" (then they type it).

6. **Stale or conflicting README claims.** Quote the line:
   "Your README says 'Currently learning React' and no repo uses React. Keep it, update it, or remove it?"

Record every answer as owner-stated, or as confirmed if it confirmed an inference, with the question it answered.

## 5. Show the ledger before design

`ledger.py draft` (run right after collect) has already written every candidate fact: the current README's lines and links (doubled URLs fixed), the profile fields, each in-depth repo with its **full detail** (stack table rows, status line, commit share, stars, live link, dependencies), merged PRs grouped by repo with their titles, and your inferences. Apply the interview answers with its commands, never by hand-editing JSON:

```
ledger.py keep proj-fastapi proj-typer proj-sqlmodel   # featured
ledger.py drop proj-old-blog --why "owner: not featured"
ledger.py confirm infer-languages                       # an inference they said yes to
ledger.py add thesis "Tools where Python type hints do the work" --source interview:remember
ledger.py set proj-fastapi --claim "FastAPI: a Python web framework for building APIs, based on standard type hints"
ledger.py summary                                       # what you show the owner
```

Show the owner `ledger.py summary`, grouped as: what you will say, what they confirmed, what you are leaving out and why. Each kept project lists its details: **the owner approves the details here**, so the build can use a stack item, a status line or a PR title without a second approval later. Drop any detail they don't want shown (`set <id> --detail ...` replaces the list).

The owner approves it or corrects it. Then run `ledger.py approve`: undecided owner-stated lines are kept (their own words carry over), and undecided observed ones are left out. Design starts from the approved ledger only.

Anything the owner says later that will appear on the page (a thesis line from the design questions, a "looking for internships" line) goes in with `ledger.py add` the moment they say it.

## 6. Ledger entry format

Each entry in `.proofmd/evidence.json`:

```json
{
  "id": "proj-fastapi",
  "claim": "FastAPI: a Python web framework for building APIs, based on standard type hints",
  "kind": "observed",
  "sources": ["repo:https://github.com/fastapi/fastapi"],
  "details": ["commits · owner is the top contributor", "live · https://fastapi.tiangolo.com",
              "stack · Starlette for the web parts, Pydantic for the data parts", "signals · tests, ci_folder, license"],
  "status": "keep",
  "note": ""
}
```

`status` is `draft`, `keep` or `dropped`; only `keep` reaches the README. For owner-stated entries, `sources` names where they said it: `"profile-readme:line 12"`, `"profile-field:bio"`, or `"interview:q3"`. `check.py` flags any name or number in the README that no kept entry's claim, details or sources contain.