#!/usr/bin/env python3
"""
A class that should trigger SQL injection warnings
"""

import sqlite3
import os
import sys


def inject_db(db_path: str = "issues.db", injected_code="%"):
    """
    Makes a query against the DB that should be risky.

    Args:
        db_path: Path to the SQLite database file
    """
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Check if table exists, create if it doesn't
        cursor.execute(f"SELECT code, ShortDescription FROM main.ISSUES WHERE code like '{injected_name}'")
        rows = cursor.fetchall()
        for row in rows:
            print(row)
        conn.close()
        return True

    except sqlite3.Error as e:
        print(f"Database error: {e}")
        return False
    except Exception as e:
        print(f"Unexpected error: {e}")
        return False


if __name__ == "__main__":
    # Allow custom db path via command line argument
    db_path = sys.argv[1] if len(sys.argv) > 1 else "issues.db"
    injected_name = sys.argv[2] if len(sys.argv) > 2 else "Issues"

    success = inject_db(db_path)
    sys.exit(0 if success else 1)

