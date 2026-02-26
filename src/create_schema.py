import duckdb
import os
from pathlib import Path

SCHEMA_FILE = Path("schemas/upd_v1.sql")
OUTPUT_DB = Path("outputs/mnist.upd")

def main():
    OUTPUT_DB.parent.mkdir(exist_ok=True)
    if OUTPUT_DB.exists():
        os.remove(OUTPUT_DB)

    con = duckdb.connect(str(OUTPUT_DB))
    con.execute(SCHEMA_FILE.read_text())

    # Metadata minimale UPD
    con.execute("""
        INSERT INTO metadata VALUES
        ('Schema-Type', 'Universal Portable Dataset'),
        ('Schema-Version', '1.0'),
        ('Schema-Flavor', 'Vanilla'),
        ('Built-By', 'upd-mnist'),
        ('Build-Tool', 'duckdb')
    """)

    con.close()
    print("UPD schema created")

if __name__ == "__main__":
    main()