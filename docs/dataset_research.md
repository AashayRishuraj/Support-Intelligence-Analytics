# Dataset Research — Initial Findings

## Primary candidate

- Repository: `s2pidape/support-ticket-dataset`
- URL: https://huggingface.co/datasets/s2pidape/support-ticket-dataset
- Format shown: Parquet
- License shown by Hugging Face: CC BY 4.0 (attribution required; confirm full terms and author attribution before redistribution)
- Two configurations: `humans_only` (1.5M rows, 38 columns) and `with_ai` (1.5M rows, 39 columns), according to the dataset card/listing.
- Dataset is explicitly tagged synthetic. The dataset author describes the two worlds as matched/counterfactual; this must be verified from the card and paired-key audit before any comparative analysis.

## Visible schema coverage

Ticket ID, created timestamp, issue description, category, issue type, product, channel, region, language, customer attributes, subscription type, tenure, previous tickets, segment, priority, complexity score, assigned team, assigned agent, status, escalation fields, reopen count, first-response time, resolution time, paused time, wall-clock resolution time, resolution timestamps, resolved-by, resolution notes, SLA target, SLA breach flag/margin and customer satisfaction score.

## Initial feasibility

Strong coverage for operational analytics: volume, channel, category, priority, first response, resolution, SLA, escalation, reopen, agent/team and satisfaction. The data also supports a carefully bounded synthetic automation comparison if paired design and treatment definitions are verified.

## Observed risks from the public viewer

- `resolution_time_hours` displays a negative minimum (-192).
- Some sample rows show large differences between duration fields and timestamps; metric definitions need to be checked.
- Several records have null resolution-related fields for open/on-hold/pending/cancelled statuses, which may be legitimate and must not be imputed indiscriminately.
- Customer names/emails are present in the synthetic records. They will be excluded or pseudonymized in public exports and screenshots.
- Sampled `sla_breach_margin` values can be negative; definition and sign convention must be verified.

## Verification status

This is web-level metadata and viewer inspection only. No full local download, row count reconciliation, checksum, complete null profile, duplicate audit or license-file inspection has yet been completed.

## Full dataset-card methodology caveats (reviewed)

The author states that the two configurations are matched row-for-row by `ticket_id`; all fields other than assignment/routing-related fields are copied. In particular, the `humans_only` timing/SLA/CSAT fields are copied from the AI world and must not be interpreted as human-only outcome measurements. The `with_ai` configuration is therefore the preferred single-world source for ticket operations analysis; the `humans_only` configuration may only be used for explicitly limited assignment/headcount counterfactual demonstrations, not a human-vs-AI resolution-time comparison.

Additional author-documented limitations:
- `issue_description` is template-generated and one-to-one with `issue_type_id`; do not claim meaningful NLP intent benchmark performance.
- `resolution_notes` has only 10 distinct values and is not actual customer-agent dialogue.
- The generated data is stationary over the twelve quarters; it is not appropriate for demonstrating meaningful concept drift.
- `product`, `channel`, `customer_segment` and `subscription_type` are described by the author as intentionally uninformative for the automation outcome. This must be independently checked before any inference.
- The author reports 152,745 null `auto_resolved` values in `with_ai`, representing unresolved/open outcomes; these are unknown labels, not negatives.

## Revised scope decision

Use `with_ai` as the provisional primary configuration for the support operations project. It has 1.5M rows and operational fields, but every finding will be explicitly described as a result from a synthetic simulation. Do not compare human-only versus AI resolution times or claim actual agent productivity. If the primary objective changes to analysis of real-world service performance, this dataset should be rejected in favor of a verified real-world source, even if smaller.
