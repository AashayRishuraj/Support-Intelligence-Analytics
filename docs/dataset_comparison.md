# Dataset Comparison — Phase 1

| Candidate | Published scale | Relevant fields / focus | License shown | Limitations / assessment |
|---|---:|---|---|---|
| `s2pidape/support-ticket-dataset` (`with_ai`) | 1.5M rows, 39 columns | Ticket operations, first response, resolution, SLA, escalation, reopen, CSAT, teams/agents, automation label | CC BY 4.0 | Synthetic; descriptions are templated; notes have 10 distinct values; stationary; matched `humans_only` timings are copied from AI world. Strongest operational field coverage if used as one synthetic scenario with clear caveats. |
| `Saif7800/customer_qa_dataset` | 500,700 conversations | Multi-turn dialogue, intent and conversational data | CC0 1.0 | Primarily NLP/dialogue benchmark, not operational ticket lifecycle analytics; public viewer reports a schema-loading error. |
| Kaggle Customer Support Ticket Dataset (Suraj520) | 8,469 tickets | Customer, product, ticket type/status, response/resolution, satisfaction | Not verified in this review | Small; a public project using it reports response time on 66.7% and resolution/CSAT on 32.7% of rows, with satisfaction only on closed tickets. |

## Selection recommendation

Select `with_ai` as the provisional primary dataset for a **synthetic customer support operations case study**, subject to a successful local download and data-quality audit. It offers the strongest operational coverage and scale. It is not suitable for claims about real-world company performance, real agent productivity, real customer dialogue/NLP, concept drift, or a human-versus-AI resolution-time causal comparison.

If the project is required to represent real-world observed service performance rather than a simulation, do not select this dataset; continue searching for a smaller but genuinely observed and properly licensed source.

## Sources

- https://huggingface.co/datasets/s2pidape/support-ticket-dataset
- https://huggingface.co/datasets/Saif7800/customer_qa_dataset
- https://github.com/Murikishravani/Customer_Satisfaction_Ticket_Prediction (describes the 8,469-row Kaggle dataset and its sparsity)
