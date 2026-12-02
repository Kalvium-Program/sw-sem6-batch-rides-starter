"""Prepared connection helpers. You do not need to change this file."""
import hashlib
import os

import psycopg

DATABASE_URL = os.environ.get("DATABASE_URL", "postgresql://de:de@localhost:5432/bikes")


def connect(autocommit=False):
    """autocommit=False (the default): one connection is one transaction.
    It commits when the with-block ends and rolls back if anything raises.
    autocommit=True: every statement is saved the moment it runs."""
    return psycopg.connect(DATABASE_URL, autocommit=autocommit)


def file_sha256(path):
    """Fingerprint of the exact input bytes. Same bytes, same hash."""
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()
