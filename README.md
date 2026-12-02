# Raw batch practice: rides

Needs Docker Desktop (with Compose), Python 3.12 (the course pins 3.12; see `.python-version`) and Git. Everything runs on your laptop.

```bash
docker compose up -d --wait          # PostgreSQL 16; raw schema and batch ledger created
python3.12 -m venv .venv          # Windows: py -3.12 -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Load the files, then check the ledger and the raw counts:

```bash
python load_rides.py inputs/rides_2026-03-09.csv
python load_rides.py inputs/rides_2026-03-09_redelivered.csv
python load_rides.py inputs/rides_2026-03-09_correction.csv
docker compose exec db psql -U de -d bikes -f /sql/check.sql
```

Simulate a crash part-way through a load:

```bash
python load_rides.py inputs/rides_2026-03-09.csv --fail-after 2
```

Start again from an empty database: `docker compose down -v`, then `docker compose up -d --wait`.
