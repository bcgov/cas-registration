# Penalties and interest

An obligation can have two kinds of penalty, and their invoices can also incur FAA interest. See [Compliance obligation](./obligation.md) for the obligation timeline and Penalty Status values.

## Automatic Overdue Penalty

- **When**: the compliance deadline has passed and the obligation isn't fully paid yet, or the operator submitted a non-supplementary report after the compliance deadline.
- **Accrual**: daily, at 0.38% of the unpaid balance.
- Subject to the Financial Administration Act (FAA): if the penalty isn't paid within 30 days, or by the invoice due date, FAA interest is charged.

## GGEAPAR Interest

- **When**: the operator submits a supplementary report after the compliance deadline. They immediately owe GGEAPAR Interest for the late submission.
- **Accrual**: daily, at an annual rate of prime + 3% of the unpaid balance.
- Subject to the Financial Administration Act (FAA): if it isn't paid within 30 days, or by the invoice due date, FAA interest is charged.

## FAA Interest

- Applies to these invoices:
  - Compliance obligation
  - Automatic Overdue Penalty
  - GGEAPAR Interest
- Charged on an invoice **if the operator doesn't fully pay it by the invoice due date**.
- If an obligation has incurred FAA interest, it has also generated a penalty, because the obligation was met after the invoice due date.
- If the obligation is fully paid but the FAA interest isn't, the Penalty Status is **NOT PAID** and the Compliance Status is **Obligation met – Interest not paid**.

## Penalty emails

Emails sent to user operators about penalties and interest:

| Title                                             | Purpose                                                                                                                                     | When BCIERS sends it                                                                                                                            |
| ------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| BCIERS Notification – Compliance Obligation Unmet | Tells operators a penalty is now accruing. The penalty invoice isn't generated until the obligation is fully paid.                          | December 1 at 4 AM, after the compliance deadline                                                                                               |
| BCIERS Notification – Penalty Due                 | Tells operators the penalty invoice has been generated, and will accrue FAA interest if not paid within 30 days or by the invoice due date. | The next overnight process after the payment is past the invoice due date, the Penalty Status is ACCRUING and the obligation has been fully met |
| BCIERS Notification – Penalty Paid                | Tells operators the penalty has been paid.                                                                                                  | The next overnight process after the penalty invoice is fully paid and the Penalty Status is NOT PAID                                           |
