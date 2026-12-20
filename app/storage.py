"""Load and save the team's records in data/records.csv."""
import csv

<<<<<<< HEAD
def save_records(records, path):
    """Returns the header and a line per record - returns how many records it saved"""
    with open(path, "w", newline="", encoding="utf-8") as csvfile:
        fieldnames = ["title", "member", "days_kept"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for record in records:
            if not all(field in record for field in fieldnames):
                raise ValueError("Malformed record: missing fields")
            writer.writerow(record)
    return len(records)
=======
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
>>>>>>> origin/main
