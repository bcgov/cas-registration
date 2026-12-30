# Compliance test pre-requisites

Set these up in Django Admin before submitting the report you're testing with, depending on what you expect the obligation to do.

## Load eLicensing interest rates

**Purpose**: needed if you expect the obligation to incur a penalty.

1. In Django Admin, go to the **Elicensing Interest Rates** table.
2. Click **Sync interest rates from eLicensing** (the button at the top right of the table list).

## Set invoice_generation_date to a past date

**Purpose**: you want the obligation to have an invoice.

1. In Django Admin, go to the **Compliance Periods** table.
2. Select the compliance period for the reporting year of the report that will generate the obligation.
3. Change the invoice generation date to a past date.

Do this before submitting the report.

## Set invoice_generation_date to a future date

**Purpose**: you **don't** want the obligation to have an invoice (it stays as Obligation – pending invoice creation).

1. In Django Admin, go to the **Compliance Periods** table.
2. Select the compliance period for the reporting year of the report that will generate the obligation.
3. Change the invoice generation date to a future date.

Do this before submitting the report.

## Set compliance_deadline to a past date

**Purpose**: you want to generate an obligation that will incur GGEAPAR Interest.

1. In Django Admin, go to the **Compliance Periods** table.
2. Select the compliance period for the reporting year of the report that will generate the obligation.
3. Change the invoice generation date and the compliance deadline to past dates.

Do this before submitting the report.

## Set compliance_deadline to a future date

**Purpose**: the current date is past the compliance deadline, but you want to generate an obligation that won't incur GGEAPAR Interest.

1. In Django Admin, go to the **Compliance Periods** table.
2. Select the compliance period for the reporting year of the report that will generate the obligation.
3. Change the invoice generation date and the compliance deadline to future dates.

Do this before submitting the report.
