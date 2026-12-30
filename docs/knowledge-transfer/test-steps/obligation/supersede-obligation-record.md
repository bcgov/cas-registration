# Test steps: supersede an obligation record

Creates a [superseded](../../compliance/supersede.md) compliance report version from an obligation that doesn't have an invoice yet.

Before you start:

1. Complete the [pre-requisites](../pre-requisites.md) that apply to your test.
2. [Set invoice_generation_date to a future date](../pre-requisites.md#set-invoice_generation_date-to-a-future-date), so the obligation stays as **Obligation – pending invoice creation**. An obligation can only be superseded before its invoice is generated.
3. Complete [Submit a non-supplementary report that generates an obligation](./submit-non-supplementary-report-generating-obligation.md).

## Steps

1. Log in as `bc-cas-dev`.
2. Click **Current Reporting Year** under the Reporting tile.
3. Click **Continue** for _Compliance SFO – Obligation not met_.
4. Click **Save & Continue** until you reach the Sign-off page.
5. Sign off and submit the report.
6. Go back to the current reporting year grid.
7. Click **Create Supplementary Report** for _Compliance SFO – Obligation not met_.
8. Click **Save & Continue** until you reach the Production Data page.
9. Change the values of the Annual Production fields.
10. Click **Save & Continue** until you reach the Review Changes page. The Excess Emissions value should have changed.
11. Enter a reason for change.
12. Click **Save & Continue** and fill out the required pages until you reach the Sign-off page.
13. Sign off and submit the report.
