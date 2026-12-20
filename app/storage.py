"""Load and save the team's records in data/records.csv."""
import csv

def load_records(path):
    """Return the records in the CSV file at path; skip rows whose numbers cannot be converted."""

    records = []
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            try:
                records.append({"title": row["title"],"member": row["member"],"days_kept": int(row["days_kept"]),})
            except ValueError:
                continue
    return records
