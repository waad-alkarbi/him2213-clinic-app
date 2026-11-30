"""Waad-alkarbi: CSV persistence, record lookup, and sorting."""

import csv
import os
from pathlib import Path
import tempfile

from salma_yanoof_functions import Patient
from member3_functions import parse_appointment


CSV_FIELDS = [
    "patient_id", "name", "age", "emirate", "fee",
    "triage", "appointment", "active",
]


# Load every record, rejecting damaged files rather than silently losing rows.
def load_records(file_path):
    patients = []
    seen_ids = set()
    occupied_slots = set()
    try:
        with Path(file_path).open("r", newline="", encoding="utf-8") as csv_file:
            reader = csv.DictReader(csv_file, strict=True)
            if reader.fieldnames != CSV_FIELDS:
                raise ValueError("CSV columns are missing, reordered, or invalid.")
            for line_number, row in enumerate(reader, start=2):
                try:
                    if None in row or any(value is None for value in row.values()):
                        raise ValueError("Incorrect number of CSV fields.")
                    if row["active"] not in ("True", "False"):
                        raise ValueError("Active must be True or False.")
                    patient = Patient(
                        row["patient_id"], row["name"], int(row["age"]),
                        row["emirate"], float(row["fee"]), row["triage"],
                        row["appointment"], row["active"] == "True",
                    )
                    if patient.patient_id in seen_ids:
                        raise ValueError("Duplicate fake patient ID.")
                    if patient.appointment:
                        parse_appointment(patient.appointment)
                        if patient.appointment in occupied_slots:
                            raise ValueError("Duplicate appointment slot.")
                        occupied_slots.add(patient.appointment)
                    seen_ids.add(patient.patient_id)
                    patients.append(patient)
                except (ValueError, TypeError, OverflowError) as error:
                    raise ValueError(f"CSV row {line_number}: {error}") from error
        return patients
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        raise ValueError(f"Cannot load records: {error}") from error


# Save through a temporary file so a failed write preserves the previous CSV.
def save_records(patients, file_path):
    temporary_path = None
    try:
        destination = Path(file_path)
        with tempfile.NamedTemporaryFile(
            mode="w", newline="", encoding="utf-8", delete=False,
            dir=destination.parent, prefix=".clinic-", suffix=".tmp",
        ) as csv_file:
            temporary_path = Path(csv_file.name)
            writer = csv.DictWriter(csv_file, fieldnames=CSV_FIELDS)
            writer.writeheader()
            for patient in patients:
                writer.writerow(patient.to_dict())
            csv_file.flush()
            os.fsync(csv_file.fileno())
        os.replace(temporary_path, destination)
        return True
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        print(f"Save failed; previous records were kept. Reason: {error}")
        return False
    finally:
        if temporary_path is not None:
            try:
                temporary_path.unlink(missing_ok=True)
            except OSError:
                print("Warning: a temporary save file could not be removed.")


# Find an exact fake ID or case-insensitive partial name and return matches.
def search_records(patients, query):
    normalized_query = query.strip().upper()
    if not normalized_query:
        return []
    return [
        patient for patient in patients
        if patient.patient_id == normalized_query
        or normalized_query in patient.name.upper()
    ]


# Return the single patient with an exact fake ID, or None if not found.
def find_patient_by_id(patients, patient_id):
    normalized_id = patient_id.strip()
    for patient in patients:
        if patient.patient_id == normalized_id:
            return patient
    return None


# Return a sorted copy, leaving the original collection unchanged.
def sort_records(patients, sort_by):
    priority = {"URGENT": 0, "SOON": 1, "ROUTINE": 2, "NOT ASSESSED": 3}
    if sort_by == "name":
        return sorted(patients, key=lambda patient: patient.name.upper())
    elif sort_by == "age":
        return sorted(patients, key=lambda patient: (patient.age, patient.name.upper()))
    elif sort_by == "triage":
        return sorted(patients, key=lambda patient: (
            priority[patient.triage], patient.name.upper(),
        ))
    elif sort_by == "appointment":
        return sorted(patients, key=lambda patient: (
            patient.appointment or "9999", patient.name.upper(),
        ))
    else:
        raise ValueError("Choose name, age, triage, or appointment.")
