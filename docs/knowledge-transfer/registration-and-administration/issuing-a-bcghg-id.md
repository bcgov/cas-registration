# Issuing a BCGHG ID

The BC Greenhouse Gas ID (BCGHG ID) is an 11-digit ID assigned to an operation or facility.

## BCGHG ID format

| Position    | Length   | Meaning                                                                                            |
| ----------- | -------- | -------------------------------------------------------------------------------------------------- |
| First digit | 1 digit  | Operation type: **1 = LFO** (Linear Facilities Operation), **2 = SFO** (Single Facility Operation) |
| Next digits | 6 digits | The operation's primary NAICS code                                                                 |
| Last digits | 4 digits | A zero-padded sequence number, unique and incremental (the same approach as the BORO ID)           |

## BCGHG IDs for facilities

- A facility's first digit is also decided by the operation type, so a Large Facility in an LFO gets an auto-generated ID starting with 1. The next 6 digits come from the operation's primary NAICS code.
- For an SFO, the facility inherits the operation's BCGHG ID.

## Who can override the rules

A user with the `cas_director` role can bypass the rules above, except that the ID must still be 11 digits and must be unique.

## What happens if the operator updates the primary NAICS code after a BCGHG ID is issued?

- The system does **not** automatically update the BCGHG ID to reflect the new primary NAICS code.
- The director can either clear the issued BCGHG ID and issue a new one, or edit the current one, as long as the new ID isn't used by any other operation or facility.
- For LFOs, the facilities' IDs don't pick up the new primary NAICS code either. Follow the same steps to update them.
