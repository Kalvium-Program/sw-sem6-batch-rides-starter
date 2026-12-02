CREATE SCHEMA raw;

-- The batch ledger: one row per input file we have ever loaded.
-- The UNIQUE constraint is the guard: the same bytes from the same source can be claimed only once.
CREATE TABLE raw.load_batches (
    batch_id       bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    source         text NOT NULL,
    content_sha256 text NOT NULL,
    file_name      text NOT NULL,
    row_count      integer NOT NULL,
    loaded_at      timestamptz NOT NULL DEFAULT now(),
    UNIQUE (source, content_sha256)
);

-- Raw ride rows. Values kept as text, exactly as sent.
-- No UNIQUE on ride_id: a ride may legitimately arrive again in a correction file.
CREATE TABLE raw.rides (
    ride_id     text,
    started_at  text,
    ended_at    text,
    batch_id    bigint REFERENCES raw.load_batches (batch_id),
    source_line integer
);
