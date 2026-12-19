[简体中文](EXAMPLE.md) · English

# A missed order

A fictional walkthrough. No live project tests were run.

**Goal.** Include the entire final day in the store’s local time. Keep the next day out. Change only the query. Do not release.

**First build.** The builder sets the cutoff to 23:59:59. Every whole-second fixture passes.

**Independent check.** The reviewer has already picked two orders, one at 23:59:59.500 and one at midnight the next day. With millisecond precision the first order is lost. One expected, zero returned. Send the build back. If precision is unknown, inspect the column and driver before deciding.

**Second build.** Use an exclusive upper bound at the next local midnight. Add fractional-second, month-end and year-end cases. Construct calendar boundaries in the store’s time zone and check daylight saving transitions.

**Review.** Verify the new candidate, callers and time transitions. Reuse unaffected style tests. Mark missing real database evidence as pending. User acceptance remains open until the user responds.
