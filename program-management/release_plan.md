# Proposed release plan

No production rollout or live release gate is verified in this repository.
The [related synthetic demo](https://github.com/benderla/network-attack-detection/blob/main/docs/synthetic-integration-validation.md)
covers a separate scoring and monitoring example.

## Phases

| Phase | Proposed scope | Evidence required before advancing |
| --- | --- | --- |
| Alpha | Internal testing | Reproducible model tests, schema checks and a reviewed test report |
| Beta | Limited deployment | Approved labeled holdout results, load test, monitoring and response drill |
| GA | Production rollout | Signed release review, rollback drill and verified service objectives |

## Proposed measurable gates

The limits below come from the [proposed SLOs](../metrics/service_level_objectives.md).
They need operating-team approval. A weekly review window is proposed for
all gates, following the existing weekly model review. Confirm the window,
minimum sample sizes and exclusions before launch.

| Measure | Proposed pass rule | Evidence | Proposed owner |
| --- | --- | --- | --- |
| Availability | At least 99.9% | Available time divided by monitored time | Platform Engineering |
| Latency | p95 below 200 ms | API response times during the agreed window | Platform Engineering |
| Precision | Above 85% | True positives divided by all flagged cases on labeled data | ML Team |
| False-positive rate | Below 10% | False positives divided by all labeled benign cases | Security and ML Team |
| API errors | Limit to be approved | Failed requests divided by all requests | Platform Engineering |
| Data quality | Limit to be approved | Invalid or missing records divided by all records | Data Engineering |
| Alert volume | Limit to be approved | Alerts per agreed time window | Security Team |

Missing data, a zero denominator or an unapproved window leaves the gate
open. Record the actual values, sample sizes, window, model version and
reviewer in the decision log. These roles are proposals from the
[stakeholder map](stakeholder_map.md). Confirm named owners and the release
decision maker before advancing.

## Proposed rollout

The 10%, 50% and 100% traffic steps are planning targets. The TPM is the
proposed release coordinator. Obtain the release owner's approval at each
step after reviewing the gates and incident response drill.

## Stop and rollback

Pause expansion on a failed or unknown gate, including error rate, data
quality and alert volume. The operating team must approve their limits
before rollout. Platform Engineering coordinates
rollback to the last verified version with the release owner. Record the
decision and recovery check in the decision log. No automatic retraining
or rollout is authorized by this plan.
