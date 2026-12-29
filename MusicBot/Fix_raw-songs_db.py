import csv
import sqlite3
from pathlib import Path


root = Path(__file__).resolve().parent
source = root / "songs.db"
destination = root / "songs.sqlite"


def quote_identifier(value):
    return '"' + value.replace('"', '""') + '"'


with source.open("r", encoding="utf-8-sig", newline="") as csv_file:
    reader = csv.reader(csv_file)
    header = next(reader)
    rows = list(reader)

with sqlite3.connect(destination) as connection:
    connection.execute("DROP TABLE IF EXISTS songs")
    columns = ", ".join(f"{quote_identifier(name)} TEXT" for name in header)
    connection.execute(f"CREATE TABLE songs ({columns})")

    placeholders = ", ".join("?" for _ in header)
    connection.executemany(
        f"INSERT INTO songs VALUES ({placeholders})",
        rows,
    )
    row_count = connection.execute("SELECT COUNT(*) FROM songs").fetchone()[0]

print(f"Created {destination.name}: {len(header)} columns, {row_count} rows")

# Aku pake AI karena dbnya gabisa di acsess jadi Micho pake AI buar bikin ini script buat convert CSV ke sqlite