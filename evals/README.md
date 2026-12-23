# Tests of the library

Six jobs, each with a checklist of 20 things that hurt a user or an operator when they are missing. Someone who had not seen the library wrote the jobs and the checklists, and the rules were finished before their author read a checklist. The author had seen the six jobs by then, not the lists.

| Job | Without | With |
|---|---|---|
| [Booking](booking/job.md) | 45 | 58 |
| [Shared list](shared-list/job.md) | 51 | 56 |
| [Shop page](shop-page/job.md) | 39 | 46 |
| [Nightly charges](nightly-charges/job.md) | 56 | 55 |
| [Sharing](sharing/job.md) | 42 | 52 |
| [Invoice email](invoice-email/job.md) | 40 | 42 |
| **All, out of 360** | **273** | **309** |

Each number adds up three runs of one job, 60 points at most. Every score is in [results-2026-12-24.json](results-2026-12-24.json).

## How it was run

- One strong model, December 2026. Three agents did all six jobs with only their own knowledge, and three did them with `skills/hashiya` beside them. Nothing else differed.
- One reviewer per job, also an agent, scored all six answers, in a shuffled order and without being told where they came from.
- The jobs were scored from the code. Nobody used the pages or ran the servers for this.

## What it does not show

- Three runs per side is few. One or two points of difference on a job is noise.
- The checklists ask for things a demanding reviewer asks for, and so do the rules. A checklist about something else might show less.
- Agents with the library used a third more tokens and a quarter more time.
- After the test, the rules on outages, on values read by a model and on missing facts were corrected, because of mistakes it showed. That version has not been tested.

## Run it again

Give an agent `job.md` and nothing else from the folder. Give another one the same job and the skill. Shuffle the answers, and have a third one, which has seen neither, score them with `checklist.md`: 1 if the code does it, 0 if not. Use at least three runs.
