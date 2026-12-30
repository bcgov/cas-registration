# Superseded compliance report versions

A compliance report version is marked **Superseded** (spelled `Superceded` in the code) when a supplementary report fully replaces it before any binding action has happened on it. The previous version is retired in favour of the new one. It isn't deleted; its status becomes Superseded.

## When a compliance report version is superseded

- **Scenario A, obligation without an invoice**: the operation has an obligation but no invoice yet (Compliance Status is **Obligation – pending invoice creation**), and the operator submits a supplementary report for the operation.
- **Scenario B, earned credits not yet requested**: the operation has earned credits, but the operator hasn't requested issuance yet (the issuance status in Compliance Earned Credit is **Credits not issued**), and the operator submits a supplementary report for the operation.

## What happens to a superseded version's data

- The compliance report version's status is set to Superseded.
- The compliance obligation record is deleted (Scenario A).
- The compliance earned credit record is deleted (Scenario B).
- The superseded version is hidden from the Compliance Summaries grid.
- Superseded versions are left out of the penalty accrual reminder email.
