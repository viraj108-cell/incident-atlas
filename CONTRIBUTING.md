# Contributing

## Rules for a record

1. **Public, first-party sources only.** The source should be the organization's own postmortem, incident report or status-page writeup. News coverage alone isn't enough.
2. **Read the whole write-up.** Fill fields only from what it says. If it doesn't give a duration, `duration_minutes` is `null`.
3. **Own words, short.** `title`, `impact` and `lessons` are brief paraphrases. Don't paste sentences from the source.
4. **One incident per file.** If a write-up covers several separate incidents, make one record per incident with the same `source_url` plus a `#n` suffix in the id.

## Fields

| field | type | notes |
|---|---|---|
| `id` | string | `<org-slug>-<incident_date>-<short-slug>`, matches the filename |
| `organization` | string | |
| `title` | string | under 90 characters |
| `incident_date` | `YYYY-MM-DD` | the day it started (UTC if stated) |
| `published_date` | `YYYY-MM-DD` or null | |
| `source_url` | string | https |
| `duration_minutes` | int or null | start of customer impact to resolution |
| `impact` | string | one or two sentences |
| `services` | list of strings | lowercase |
| `trigger` | category | see `TAXONOMY.md` |
| `root_cause` | category | |
| `contributing_factors` | list | |
| `detection` | category | |
| `time_to_detect_minutes` | int or null | |
| `mitigation` | list | |
| `lessons` | list of strings | up to 3 |
| `tags` | list of strings | lowercase, optional extras |
| `added` | `YYYY-MM-DD` | |

Files go in `data/incidents/<incident year>/<id>.json`.
