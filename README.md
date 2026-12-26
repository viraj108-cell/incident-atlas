# incident-atlas

Companies write good postmortems when things break, but they're spread across a hundred blogs and all look different. I'm putting them in one format so you can ask things like how often a config change was the cause.

The full list is in [INDEX.md](INDEX.md). Each incident is one JSON file, like this:

```json
{
  "id": "example-2024-03-05-config-push",
  "organization": "Example Corp",
  "title": "Bad config push took down the API gateway",
  "duration_minutes": 94,
  "trigger": "config_change",
  "root_cause": "bad_config",
  "detection": "automated_alert",
  "mitigation": ["config_revert"]
}
```

That one is made up and shortened. Real ones link to the company's own write-up. If the write-up doesn't say something, it's marked unknown and not guessed. [TAXONOMY.md](TAXONOMY.md) explains the categories.

If you know a good one that's missing, open a pull request. [CONTRIBUTING.md](CONTRIBUTING.md) has the format.

Records are CC BY 4.0 and the code is MIT. The postmortems belong to the people who wrote them.
