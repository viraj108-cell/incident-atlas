# Categories

Pick the single best value for `trigger`, `root_cause` and `detection`. `contributing_factors` and `mitigation` are lists. Use `unknown` when the write-up doesn't say; never infer.

## trigger: what set it off
| value | meaning |
|---|---|
| deploy | a code or binary rollout |
| config_change | a configuration or policy change |
| feature_flag | a flag or experiment toggle |
| infrastructure_change | planned changes to hosts, clusters, networks, databases |
| maintenance_operation | a routine operational task (migration, failover test, cleanup) |
| traffic_surge | organic or unexpected load increase |
| dependency_failure | a third-party or internal dependency failed first |
| hardware_failure | disks, hosts, power, cooling |
| network_event | fiber cut, peering issue, upstream network fault |
| certificate_expiry | a cert or credential expired |
| time_or_date | leap second, DST, date rollover, clock skew |
| data_change | unusual or malformed input data |
| security_event | attack, DDoS, abuse |
| unknown | not stated |

## root_cause: the underlying defect
| value | meaning |
|---|---|
| software_bug | a defect in code |
| bad_config | an invalid or harmful configuration |
| capacity_exhaustion | ran out of CPU, memory, disk, connections, quota |
| resource_leak | gradual exhaustion from a leak |
| cascading_failure | failure spread through retries, overload or shared fate |
| retry_storm | retries specifically amplified load |
| single_point_of_failure | one component with no redundancy |
| dependency_outage | the root problem was in a dependency |
| operator_error | a mistaken manual action |
| data_corruption | bad or lost data |
| race_condition | concurrency or ordering bug |
| expired_credential | certificate, key or token expiry |
| dns | DNS misconfiguration or failure |
| routing | BGP or other routing misconfiguration |
| unknown | not stated |

## contributing_factors (any number)
`insufficient_validation`, `global_rollout`, `missing_monitoring`, `alert_fatigue`, `slow_rollback`, `untested_failover`, `circular_dependency`, `tooling_unavailable_during_incident`, `documentation_gap`, `capacity_planning`, `lack_of_rate_limiting`, `hidden_coupling`, `stale_cache`, `manual_process`

## detection: who noticed first
| value | meaning |
|---|---|
| automated_alert | internal monitoring paged someone |
| internal_report | an employee noticed |
| customer_report | customers reported it first |
| external_monitoring | third-party monitoring |
| unknown | not stated |

## mitigation (any number)
`rollback`, `config_revert`, `failover`, `scale_up`, `traffic_shed`, `restart`, `hotfix_deploy`, `manual_data_fix`, `dependency_recovered`, `block_traffic`, `other`

## Changing the taxonomy

Add a value only when several incidents need it. Update `scripts/validate.py` in the same PR.
