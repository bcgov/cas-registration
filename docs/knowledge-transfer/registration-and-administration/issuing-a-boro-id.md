# Issuing a BORO ID

The BC OBPS Regulated Operation ID (BORO ID) is an ID assigned to regulated operations, in the format `YY-0000`.

## Rules for issuing a BORO ID

- Only an internal user with the `cas_director` role can issue a BORO ID.
- A BORO ID can only be issued to operations that are fully registered.
- A BORO ID can only be issued to regulated operations: those with a registration purpose of **OBPS Regulated Operation**, **Opted-in Operation** or **New Entrant Operation**.
- Only the system issues BORO IDs. There is currently no way to assign one manually.

## BORO ID format

The BORO ID is unique per operation. The first two digits are the year the ID was issued, followed by a 4-digit number (`<yy>-<4 digit number>`).

Example: in 2026, when the director clicks **Issue BORO ID**, the system assigns the next unused ID, such as `26-0001`.
