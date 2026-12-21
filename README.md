# incident-atlas

A structured, searchable dataset of public production-incident postmortems. It grows every weekday.

Companies publish good postmortems, but they're scattered across engineering blogs and status pages and written in a hundred formats. Lists like [danluu/post-mortems](https://github.com/danluu/post-mortems) collect links. This repo turns each one into a record with the same fields (trigger, root cause, how it was detected, how long it lasted, how it was fixed), so you can ask questions across all of them. For example: how often is a config change the trigger? How many outages were found by customers before alerts fired?

Every record links to the original write-up. Summaries are short and in our own words; the source is always the authority.

## Browse

- [`INDEX.md`](INDEX.md): every incident, newest first
- `data/incidents/<year>/*.json`: one file per incident
- [`TAXONOMY.md`](TAXONOMY.md): what each category means

<!-- STATS:START -->
**0 incidents** so far.
<!-- STATS:END -->

## Record format

```json
{
  "id": "example-2024-03-05-config-push",
  "organization": "Example Corp",
  "title": "Bad config push took down the API gateway",
  "incident_date": "2024-03-05",
  "published_date": "2024-03-08",
  "source_url": "https://example.com/blog/march-5-incident",
  "duration_minutes": 94,
  "impact": "Most API requests failed for about an hour and a half.",
  "services": ["api-gateway"],
  "trigger": "config_change",
  "root_cause": "bad_config",
  "contributing_factors": ["insufficient_validation", "global_rollout"],
  "detection": "automated_alert",
  "time_to_detect_minutes": 4,
  "mitigation": ["config_revert"],
  "lessons": ["Stage config rollouts the same way code rollouts are staged."],
  "tags": ["edge"],
  "added": "2026-12-22"
}
```

Unknown values are `null` (numbers) or `"unknown"` (categories). Nothing is guessed. Field rules are in [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Contributing

PRs adding incidents are welcome. Run `python3 scripts/validate.py` and `python3 scripts/build_index.py` before opening one.

## License

Records: CC BY 4.0. Code: MIT. Linked postmortems belong to their authors. See [`LICENSE`](LICENSE).

Maintained by Biraj Ghimire ([@viraj108-cell](https://github.com/viraj108-cell)).
