# Daily run instructions

This repo grows by one reviewed batch per weekday. A scheduled task runs this procedure. The maintainer (Biraj) reviews each PR on his phone and merges it, so the PR has to be quick to skim.

## Procedure

1. **Stop date.** If today is after 2027-12-21, do nothing except report that the one-year run has ended and the scheduled task can be deleted.
2. **Backlog check.** Count open daily PRs (see GitHub commands below). If 3 or more are open, make no new batch. Report "Skipped: N daily PRs waiting for review" and stop.
3. **Read state.** Read `TAXONOMY.md`, `CONTRIBUTING.md`, `SOURCES.md`, `RUNLOG.md`, the list of files under `data/incidents/`, and the diff of every open daily PR (see GitHub commands below). You need the set of source URLs already covered, so nothing gets added twice.
4. **Find incidents.** Target 8 to 10 new records per batch.
   - First, anything published since the last run: check the "fresh" sources in `SOURCES.md` and run a web search for recent postmortems and incident reports.
   - Then backfill older incidents from the backfill sources until the batch is full. Spread across organizations and years, and favor write-ups with real technical detail.
   - The shell can't reach most websites. Use WebSearch and WebFetch to read pages.
5. **Write records.** For each incident, fetch and read the first-party write-up itself, never just a summary of it, and fill every field per `CONTRIBUTING.md` and `TAXONOMY.md`.
   - Only record what the write-up says. Unknown is `null` or `"unknown"`. A record full of guesses is worse than no record.
   - `title`, `impact` and `lessons` are short and in your own words. Never paste sentences from the source.
   - If the source page can't be fetched or isn't first-party, skip that incident.
6. **Check.** `python3 scripts/validate.py` must pass. Then `python3 scripts/build_index.py`.
7. **Log.** Append one line to `RUNLOG.md`: `- YYYY-MM-DD: +N (M fresh, K backfill)`. If you found a good new source, add it to `SOURCES.md`.
8. **Open the PR.**
   - Branch `daily/YYYY-MM-DD` from latest `origin/main`.
   - Commit message: `Add N incidents (YYYY-MM-DD)`.
   - Push with `git -c push.negotiate=true push -u origin <branch>`.
   - Open the PR and add the `daily` label with the REST commands below, with title `Daily batch YYYY-MM-DD: N incidents`. The label already exists.
   - PR body: one line per incident: `org, date: title (trigger → root_cause, detected by X) [source](url)`. Then a "Judgment calls" list naming any record where the category choice was close, so review takes two minutes.
9. **Report.** One or two sentences: the PR link, how many incidents, how many were fresh vs backfill.

## Don'ts

- Never push to `main` directly. Never merge PRs.
- Don't add categories casually. If several incidents need a new category, add it to `TAXONOMY.md` and `scripts/validate.py` in the batch PR and call it out at the top of the PR body.
- Read comments on recently merged and closed daily PRs and apply any standing feedback.

## GitHub commands

`gh pr ...` and anything else that uses GraphQL is blocked in these sessions. Use the REST API through `gh api`:

```bash
# open daily PRs (number, branch)
gh api "repos/viraj108-cell/incident-atlas/pulls?state=open&per_page=50" \
  --jq '.[] | select(any(.labels[]; .name=="daily")) | "\(.number) \(.head.ref)"'

# diff of PR N
gh api repos/viraj108-cell/incident-atlas/pulls/N -H "Accept: application/vnd.github.diff"

# open a PR (write the body to /tmp/pr_body.md first), then label it
N=$(gh api repos/viraj108-cell/incident-atlas/pulls -f title="TITLE" -f head="daily/YYYY-MM-DD" -f base=main -F body=@/tmp/pr_body.md --jq .number)
gh api repos/viraj108-cell/incident-atlas/issues/$N/labels -f "labels[]=daily"

# recent closed PRs and their comments (for standing feedback)
gh api "repos/viraj108-cell/incident-atlas/pulls?state=closed&per_page=10" --jq '.[] | "\(.number) merged=\(.merged_at != null) \(.title)"'
gh api repos/viraj108-cell/incident-atlas/issues/N/comments --jq '.[].body'
gh api repos/viraj108-cell/incident-atlas/pulls/N/comments --jq '.[] | "\(.path): \(.body)"'
```
