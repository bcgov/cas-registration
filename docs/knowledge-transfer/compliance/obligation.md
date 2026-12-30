# Compliance obligation

## When an obligation is generated

An obligation is generated when an operator submits a report and:

- the operation's registration purpose is **OBPS Regulated Operation** or **Opted-in Operation**, and
- the **Excess Emissions** in the report's Compliance Summary section is **> 0**.

Unlike earned credits, an obligation accepts decimal values.

## Obligation statuses

The Compliance Summaries grid shows two statuses for an obligation: a Compliance Status and a Penalty Status.

### Compliance Status

- **Obligation – pending invoice creation**: the obligation exists, but its invoice hasn't been generated yet.
- **Obligation – not met**: the invoice has been generated but isn't fully paid yet.
- **Obligation – met**: the invoice has been fully paid.
- **Obligation met – Interest not paid**: the invoice incurred FAA interest, and the operator has paid the obligation but not the interest.

### Penalty Status

- **N/A**: the default. The obligation isn't subject to a penalty (yet).
- **ACCRUING**: the obligation isn't fully met and the compliance deadline has passed, so a penalty is accruing.
- **NOT PAID**: the obligation has been fully met and the previous status was ACCRUING. The penalty invoice has been generated and the user can view it, but it hasn't been paid yet.
- **PAID**: the penalty invoice has been fully paid.

More on penalties in [Penalties and interest](./penalties-and-interest.md).

## Obligation timeline

### Before the invoice generation date

- Invoices are only generated on **November 1**, or on the date in `invoice_generation_date` in the compliance period table.
- If the operator submits a report before the invoice generation date, the obligation's status is **Obligation – pending invoice creation**. They can't view the invoice yet; they can only see the amount of excess emissions on the dashboard.
- Email sent:
  - **To**: user operators
  - **Title**: BCIERS Notification – Compliance Obligation Available to View
  - **When**: a new compliance obligation is created
  - **Purpose**: tells them an obligation is ready to view

### Invoice generated (November 1)

- Once the invoice is generated (November 1, or the `invoice_generation_date`), the Compliance Status changes to **Obligation – not met** and the Penalty Status is **N/A**.
- Email sent:
  - **To**: user operators
  - **Title**: BCIERS Notification – Compliance Obligation Due
  - **When**: the obligation's invoice is successfully generated in eLicensing
  - **Purpose**: tells them the obligation can now be paid

### Reminder (November 15)

If the obligation isn't fully paid by November 15, an email is sent:

- **To**: user operators
- **Title**: BCIERS Reminder – Compliance Obligation Due on November 30th
- **When**: every year on November 15 at 4 AM
- **Purpose**: reminds them of the upcoming deadline

### Payment deadline (November 30)

The payment deadline is **November 30**, or the `compliance_deadline` date in the compliance period table.

### After the deadline (from December 1)

If the obligation isn't fully paid by December 1:

- A penalty starts accruing:
  - **Automatic Overdue Penalty**, in two cases:
    - the compliance deadline has passed and the obligation isn't fully paid yet, or
    - the operator submitted a non-supplementary report after the compliance deadline.
  - **GGEAPAR Interest**: if the operator submits a supplementary report after the compliance deadline, they immediately owe GGEAPAR Interest for the late submission.
- The Penalty Status is set to **ACCRUING**.
- If the Penalty Status is ACCRUING and the operator then fully pays the obligation, the next overnight process sets the Penalty Status to **NOT PAID** and the Compliance Status to **Obligation – met**. This means the penalty invoice has been generated, the penalty has stopped accruing, and they can view and pay it.
- Once the penalty is paid, the overnight process sets the Penalty Status to **PAID**, meaning the operator has fully met the compliance obligation.

## How payments show up in BCIERS

Payments are fetched from eLicensing in two ways:

- **On page visit**: when the operator visits the obligation review page, BCIERS fetches from eLicensing if the last refresh was more than 15 minutes ago.
- **Overnight process (2 AM)**: fetches payments and updates the Compliance Status and Penalty Status.

When the overnight process finds that the obligation has been fully paid, an email is sent:

- **To**: user operators
- **Title**: BCIERS Notification – Compliance Obligation Met (Notice of Obligation Met)
- **When**: the obligation's fee balance becomes fully paid
- **Purpose**: confirms the obligation has been paid

## Ways to pay an obligation

### Applying compliance units

Operators can apply compliance units, up to the maximum percentage allowed for the compliance period. They can use units tagged as earned credits or offset units:

- **Offset units**: the vintage year must be no more than 3 years older than the compliance period's year. Example: for compliance period 2025, only vintages 2022 to 2025 can be applied.
- **Earned credits**: any vintage can be applied, regardless of age.

### Charge rate

The amount per tonne is called the charge rate, and it changes per compliance period:

| Compliance period | Charge rate (per tonne) |
| ----------------- | ----------------------- |
| 2024              | 80                      |
| 2025              | 95                      |
| 2026              | 110                     |

### Monetary payment

Operators can pay their invoice with a monetary payment. The payment instructions are shown when they view their obligation.

### Submitting a supplementary report that reduces excess emissions

If the operator submits a supplementary report for the operation and the latest submitted version reduces the excess emissions, the reduction is applied to the outstanding obligation record.

## How supplementary reports affect an obligation

An invoice is only voided when its balance reaches $0 **and no cash was ever paid on it**. Any part of a decrease that is bigger than the amount still owed, where cash was paid, goes to [manual handling](./manual-handling.md).

| Previous compliance report version status                    | Supplementary change                                          | Effect                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| ------------------------------------------------------------ | ------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Obligation – pending invoice creation                        | Any change                                                    | The previous compliance report version is marked as superseded (see [Supersede](./supersede.md)), and a new compliance report version is created with the latest details.                                                                                                                                                                                                                                                                                                |
| Obligation – not met                                         | Excess emissions increased                                    | A new compliance obligation is created for the difference, with a new invoice.                                                                                                                                                                                                                                                                                                                                                                                           |
| Obligation – not met (no payments yet)                       | Excess emissions decreased                                    | A refund adjustment reduces the outstanding balance of the unpaid invoice(s). If it reaches $0 with no cash paid, the invoice is voided and the previous version is marked fully met.                                                                                                                                                                                                                                                                                    |
| Obligation – not met (partly paid in cash)                   | Excess emissions decreased by less than the amount still owed | A refund adjustment reduces the outstanding balance. The invoice stays open and there is no manual handling.                                                                                                                                                                                                                                                                                                                                                             |
| Obligation – not met (partly paid in cash)                   | Excess emissions decreased by more than the amount still owed | The outstanding balance is adjusted to $0 and the previous version is marked Obligation met, or Obligation met – Interest not paid if FAA interest is owed. The invoice is **not** voided. The leftover amount is cash to refund, so the new compliance report version is marked **Requires manual handling**.                                                                                                                                                           |
| Obligation – not met (operator has applied compliance units) | Excess emissions decreased                                    | A refund adjustment reduces the outstanding balance of the unpaid invoice(s). The compliance report version is marked for [manual handling](./manual-handling.md), and so are later records for the operation in the same compliance period, if either: the decrease clears the balance, so the invoice is voided with compliance units still applied to it; or the compliance units applied are now more than the maximum percentage allowed for the compliance period. |
| Obligation – met                                             | Excess emissions decreased                                    | BCIERS doesn't refund the payment automatically, whether it was a monetary payment or applied compliance units. The compliance report version is marked for manual handling, and so are later records for the operation in the same compliance period.                                                                                                                                                                                                                   |
| Obligation – met                                             | Excess emissions increased                                    | A new compliance obligation is created for the difference, with a new invoice.                                                                                                                                                                                                                                                                                                                                                                                           |
| Obligation – not met (no cash paid)                          | Excess emissions decreased beyond what was owed               | The over-corrected tonnes become new earned credits on the new compliance report version, and the obligation's invoice is voided. If cash was paid, this goes to manual handling instead.                                                                                                                                                                                                                                                                                |
| No obligation or earned credits                              | Excess emissions now > 0                                      | A new compliance obligation is created.                                                                                                                                                                                                                                                                                                                                                                                                                                  |
