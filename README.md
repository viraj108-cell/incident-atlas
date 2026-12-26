# incident-atlas

incident-atlas puts public incident postmortems from many companies into one format. You can then count, for example, how frequently a configuration change was the cause.

The full list is in [INDEX.md](INDEX.md). Each incident is one JSON file:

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

This example is not a real incident, and it is shortened. Each real record has a link to the postmortem from the company. If the postmortem does not give a value, the record says `unknown` or `null`. [TAXONOMY.md](TAXONOMY.md) explains the categories.

To add a postmortem, open a pull request in the format that [CONTRIBUTING.md](CONTRIBUTING.md) gives.

The records have a CC BY 4.0 license and the code has an MIT license. The postmortems are the property of their authors.
