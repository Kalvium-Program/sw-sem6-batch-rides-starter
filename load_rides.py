"""Land a ride file in raw.rides, safely: the same bytes load only once, and a failure writes nothing.

Run:  python load_rides.py inputs/rides_2026-03-09.csv
Test a crash:  python load_rides.py inputs/rides_2026-03-09.csv --fail-after 3
"""
import csv
import sys

from db import connect, file_sha256

SOURCE = "citibike_trips"


def load(path, fail_after=None):
    sha = file_sha256(path)
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    with connect() as conn:  # one transaction: all or nothing
        claim = conn.execute(
            "INSERT INTO raw.load_batches (source, content_sha256, file_name, row_count) "
            "VALUES (%s, %s, %s, %s) "
            "ON CONFLICT (source, content_sha256) DO NOTHING "
            "RETURNING batch_id",
            (SOURCE, sha, path, len(rows)),
        ).fetchone()

        # TODO Task 2: if claim is None, these exact bytes were loaded before.
        # Print a "skipped" message naming the file and the first 12 characters
        # of the hash, then return without inserting any rows.

        batch_id = claim[0]
        for line, row in enumerate(rows, start=2):
            if fail_after is not None and line - 1 > fail_after:
                raise RuntimeError(f"simulated crash after {fail_after} rows")
            conn.execute(
                "INSERT INTO raw.rides (ride_id, started_at, ended_at, batch_id, source_line) "
                "VALUES (%s, %s, %s, %s, %s)",
                (row["ride_id"], row["started_at"], row["ended_at"], batch_id, line),
            )
    print(f"loaded batch {batch_id}: {len(rows)} rows from {path}")


if __name__ == "__main__":
    fail = int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[2] == "--fail-after" else None
    load(sys.argv[1], fail)
