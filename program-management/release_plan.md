# Proposed release plan

No production rollout or live release gate is verified in this repository.
The [related synthetic demo](https://github.com/benderla/network-attack-detection/blob/main/docs/synthetic-integration-validation.md) covers a separate scoring and monitoring example.

## Phases

| Phase | Proposed scope | Evidence required before advancing |
| --- | --- | --- |
| Alpha | Internal testing | Reproducible model tests, schema checks and a reviewed test report |
| Beta | Limited deployment | Approved labeled holdout results, load test, monitoring and response drill |
| GA | Production rollout | Signed release review, rollback drill and verified service objectives |

## Proposed rollout

The 10%, 50% and 100% traffic steps are planning targets. The release owner
must approve each step using actual service and quality evidence. Set numeric
limits and observation windows with the operating team before starting.

## Stop and rollback

Pause expansion if error rates, latency, data quality or alert volume breach
approved limits. The release owner coordinates rollback to the last verified
version with platform engineering. Record the decision, evidence and recovery
check in the decision log. Owners and limits must be confirmed before launch.
