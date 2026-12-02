\echo '== Batch ledger =='
SELECT batch_id, source, left(content_sha256, 12) AS sha256_start, file_name, row_count
FROM raw.load_batches ORDER BY batch_id;
\echo '== Raw rows per batch =='
SELECT batch_id, count(*) AS raw_rows FROM raw.rides GROUP BY batch_id ORDER BY batch_id;
\echo '== Total raw rows =='
SELECT count(*) AS total_raw_rows FROM raw.rides;
