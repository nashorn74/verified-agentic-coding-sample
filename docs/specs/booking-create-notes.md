# Booking create implementation notes

REQ-03 uses a PostgreSQL GiST exclusion constraint. The constraint rejects a pair
when its resource IDs are equal and its `tstzrange` values overlap. The ranges
include the start and exclude the end, so touching ranges are allowed. The
`btree_gist` extension provides GiST equality for text resource IDs. The
downgrade leaves the shared extension available for other tables.

REQ-05 relies on the same constraint during the insert. PostgreSQL resolves
conflicting inserts across database connections. After the winning transaction
commits, the conflicting insert raises an exclusion violation. The API rolls
back the losing transaction and maps a violation of the named overlap constraint
to `409 booking_overlap`. The API validates the range before attempting the
insert.

I considered querying for overlaps before inserting. Two transactions under
`READ COMMITTED` can both see an empty resource, so that alone cannot guarantee
REQ-05. I also considered locking each resource row around the check and insert.
That would serialize writes for the resource and rely on every writer following
the locking protocol. The exclusion constraint expresses the overlap rule
directly and applies to all writes to the bookings table.

The migration assumes its database role can install `btree_gist` in `public`
when the extension is absent, as in the repository's Compose and CI databases.
The application treats the migrated `users` table as the registry of seeded
caller IDs. Booking IDs are generated as UUID strings and exposed as opaque IDs.
