# Manual handling (Requires manual handling)

When a compliance report version hits a case that the automatic supplementary report handling can't safely resolve, it is marked as needing manual handling. The Analyst and Director then sort it out outside BCIERS, instead of the system adjusting balances or creating earned credits automatically.

## What triggers manual handling

- **Obligation fully paid in cash, then excess emissions decreased**: the operator fully paid an obligation in cash, then submitted a supplementary report for the same operation and compliance period that decreases the excess emissions. The operator should get a refund, but it's done outside BCIERS because it involves a third-party system (eLicensing).
- **Obligation partly paid with compliance units, then excess emissions decreased past the units**: the operator partly paid an obligation by applying compliance units, then submitted a supplementary report that decreases the excess emissions by more than the units applied. The operator should get a refund, but it's done outside BCIERS because it involves a third-party system (BCCR).
- **Obligation partly paid in cash, then excess emissions decreased by more than the amount still owed**: the operator paid part of an obligation in cash, then submitted a supplementary report that decreases the excess emissions by more than the unpaid balance (the tonnes are converted to dollars using the charge rate). BCIERS clears the unpaid balance to $0 and marks the previous version as Obligation met. The invoice is not voided because cash was paid on it. The leftover amount is cash the operator should get back, but it's refunded outside BCIERS because it involves a third-party system (eLicensing).
- **Earned credits approved, then credited emissions decreased**: the earned credits were already approved, then the operator submitted a supplementary report that decreases the credited emissions. The credits can't simply be taken back; the analyst or director handles it outside BCIERS because it involves a third-party system (BCCR).

## Later report versions

Once an operation is marked as needing manual handling, every later compliance report version for that operation and compliance period is marked as needing manual handling too.
