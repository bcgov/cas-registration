# Earned credits

## When earned credits are generated

Earned credits are generated when an operator submits a report and:

- the operation's registration purpose is **OBPS Regulated Operation** or **Opted-in Operation**, and
- the **Credited Emissions** in the report's Compliance Summary section is **>= 1**.

Earned credits are whole numbers: if the credited emissions have decimals, they are rounded down.

One way to use earned credits is to apply them against an [obligation](./obligation.md).

## Earned credits statuses

Statuses users see in the Compliance Summaries grid:

- **Earned credits – not requested**: the earned credits record has been generated, but the operator hasn't requested issuance yet. This is the starting status.
- **Earned credits – issuance requested**: the operator has requested issuance and is waiting for the analyst and director to approve or decline it.
- **Earned credits – changes required**: the analyst asked the operator to enter a different BCCR Holding Account ID. The process can't move forward until they do.
- **Earned credits – declined**: either the analyst asked the operator to submit a supplementary report, or the director declined the request.
- **Earned credits – approved**: the director approved the request and the units have been issued to the BCCR Holding Account ID the operator submitted.

## Earned credits request and approval process

1. The operator requests issuance of the earned credits in BCIERS. The status changes to **Earned credits – issuance requested**.
2. The CAS Analyst reviews it first and chooses one of:
   - **Requires supplementary report**: the request is declined automatically and the status changes to **Earned credits – declined**.
   - **Requires change of BCCR ID**: the status changes to **Earned credits – changes required**. The user has to enter a different BCCR Holding Account ID and resubmit.
   - **Ready to approve**: the request goes to the CAS Director. The operator can only wait for the decision.
3. The CAS Director chooses one of:
   - **Approve**: the status changes to **Earned credits – approved**, and BCIERS asks BCCR to issue the earned credits. A project is created in BCCR named `{operation_name} {compliance_period_end_date_year} - {compliance_report_version.id}`.
   - **Decline**: the status changes to **Earned credits – declined**. The user can't submit another request for the same earned credits record, and can see the director's comment.

## How supplementary reports affect earned credits

| Previous compliance report version status                         | Supplementary change         | Effect                                                                                                                                                  |
| ----------------------------------------------------------------- | ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Earned credits – not requested                                    | Credited emissions increased | No new earned credit record. The existing record's amount is increased by the difference.                                                               |
| Earned credits – approved                                         | Credited emissions increased | A new earned credit record is created for the difference only.                                                                                          |
| Earned credits – declined, issuance requested or changes required | Credited emissions increased | A new earned credit record is created for the full amount. The old record is marked as declined.                                                        |
| Earned credits – approved                                         | Credited emissions decreased | BCIERS doesn't adjust the earned credits automatically. The new record is marked for [manual handling](./manual-handling.md), and so are later records. |
| Earned credits – not requested                                    | Credited emissions decreased | No new earned credit record. The existing record's amount is reduced by the difference.                                                                 |
| Earned credits – declined, issuance requested or changes required | Credited emissions decreased | A new earned credit record is created with the lower amount. The old record is marked as declined.                                                      |
| No obligation or earned credits                                   | Credited emissions now >= 1  | A new earned credit record is created.                                                                                                                  |
