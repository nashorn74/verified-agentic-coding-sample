# Booking create implementation notes

REQ-03 uses a PostgreSQL GiST exclusion constraint. The constraint rejects a pair
when its resource IDs are equal and its `tstzrange` values overlap. The ranges
include the start and exclude the end, so touching ranges are allowed. The
`btree_gist` extension provides GiST equality for text resource IDs. The
downgrade leaves the shared extension available for other tables.

For REQ-05, the API validates the range and takes a `FOR NO KEY UPDATE` lock on
the resource row before inserting. A test run with just the constraint exposed
a deadlock when two inserts entered PostgreSQL's exclusion check together.
The row lock makes the second insert wait for the first transaction to finish.
After the winner commits, an overlapping insert raises an exclusion violation.
The API rolls back that transaction and maps the named constraint violation to
`409 booking_overlap`. Touching or separate ranges still insert successfully.

I considered querying for overlaps before inserting. Two transactions under
`READ COMMITTED` can both see an empty resource, so that alone cannot guarantee
REQ-05. I also considered using the row lock with an application-level overlap
query as the sole protection. That would rely on every writer following the
locking protocol. The exclusion constraint expresses the overlap rule directly
and applies to all writes to the bookings table.

The migration assumes its database role can install `btree_gist` in `public`
when the extension is absent, as in the repository's Compose and CI databases.
The application treats the migrated `users` table as the registry of seeded
caller IDs. Booking IDs are generated as UUID strings and exposed as opaque IDs.
