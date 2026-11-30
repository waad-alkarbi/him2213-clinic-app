"""Third-member placeholder: appointments, educational triage, and output."""

from datetime import datetime, timedelta, timezone
from textwrap import wrap

from salma_yanoof_functions import read_integer, read_text


UAE_TIME = timezone(timedelta(hours=4))
APPOINTMENT_FORMAT = "%Y-%m-%d %H:%M"


# Print a compact text panel inspired by the selected design's separate cards.
def print_panel(title, lines):
    width = 68
    border = "+" + "-" * (width + 2) + "+"
    print(border)
    for text in [title.upper(), "-" * width, *lines]:
        for line in wrap(str(text), width=width) or [""]:
            print(f"| {line:<{width}} |")
    print(border)


# Introduce the clinic with a welcoming headline and clear demonstration limits.
def display_welcome():
    print()
    print_panel("The Clinic Project / UAE", [
        "UAE CLINIC APPOINTMENT & PATIENT TRIAGE SYSTEM",
        "Team: Salma-Yanoof and Waad-alkarbi",
        "A welcoming start. An organized visit.",
        "",
        "Register a fictional patient, plan a visit, and explore teaching",
        "categories in one Python console.",
        "",
        "FICTIONAL CLASSROOM DEMONSTRATION ONLY",
        "Never enter real names, real Emirates IDs, or real patient details.",
        "Teaching categories are not medical advice. UAE ambulance: 998.",
    ])


# Show real record totals and an assessment-progress bar, not fundraising data.
def display_clinic_overview(patients):
    total = len(patients)
    booked = sum(bool(patient.appointment) for patient in patients)
    urgent = sum(patient.triage == "URGENT" for patient in patients)
    assessed = sum(patient.triage != "NOT ASSESSED" for patient in patients)
    filled = assessed * 20 // total if total else 0
    percent = assessed * 100 // total if total else 0
    progress_bar = "#" * filled + "." * (20 - filled)
    print()
    print_panel("Clinic at a glance / fictional records", [
        f"PATIENTS: {total}   |   APPOINTMENTS: {booked}   |   URGENT LABELS: {urgent}",
        "",
        "Teaching category recorded",
        f"[{progress_bar}] {percent}%  ({assessed} of {total} records)",
        "No records yet. Start with option 1." if total == 0
        else "Counts come from your saved demonstration records.",
        "",
        "UAE time: UTC+4  |  Consultation fees: AED  |  CSV autosave",
    ])


# Validate a UAE appointment's date, half-hour slot, and demonstration hours.
def parse_appointment(value):
    appointment = datetime.strptime(value, APPOINTMENT_FORMAT).replace(tzinfo=UAE_TIME)
    if appointment.strftime(APPOINTMENT_FORMAT) != value:
        raise ValueError("Use exactly YYYY-MM-DD HH:MM.")
    if not 9 <= appointment.hour < 17 or appointment.minute not in (0, 30):
        raise ValueError("Demo clinic hours are 09:00–17:00, in half-hour slots.")
    return appointment


# Book or reschedule one future UAE-time appointment without double-booking.
def book_appointment(patient, patients):
    if not patient.active:
        print("This demo record is inactive.")
        return False
    print("Demo clinic: one appointment per slot; 09:00–16:30 daily, UAE time (UTC+4).")
    print("Enter BACK to return without changing the record.")
    while True:
        value = read_text("Appointment (YYYY-MM-DD HH:MM): ")
        if value.upper() == "BACK":
            return False
        try:
            appointment = parse_appointment(value)
            if appointment <= datetime.now(UAE_TIME):
                print("Choose a future date and time in UAE time.")
            elif any(
                other.patient_id != patient.patient_id and other.appointment == value
                for other in patients
            ):
                print("That slot is already booked. Choose another.")
            else:
                patient.appointment = value
                return True
        except (ValueError, OverflowError) as error:
            print(f"Invalid appointment: {error}")


# Store a manually selected teaching category, never a medical diagnosis.
def assign_triage(patient):
    print("\nEDUCATIONAL SIMULATION ONLY — not medical advice or clinical triage.")
    print("Choose a category for a fictional classroom scenario.")
    print("For a real medical emergency in the UAE, call ambulance 998.")
    print("1. ROUTINE\n2. SOON\n3. URGENT\n0. Back")
    choice = read_integer("Teaching category (0–3): ", 0, 3)
    categories = {1: "ROUTINE", 2: "SOON", 3: "URGENT"}
    if choice == 0:
        return False
    patient.triage = categories[choice]
    if patient.triage == "URGENT":
        print("URGENT is a fictional teaching label, not a real care recommendation.")
    return True


# Print all supplied records and return their count.
def display_records(patients):
    if not patients:
        print()
        print_panel("Patient records", [
            "No matching records.",
            "Try another fictional name or exact fake ID, or register a patient.",
        ])
        return 0
    print("\nFICTIONAL UAE PATIENT RECORDS / AED / UTC+4")
    for patient in patients:
        print_panel(patient.name, [
            f"Fake ID: {patient.patient_id}",
            f"Age: {patient.age} | Emirate: {patient.emirate}",
            f"Consultation: AED {patient.fee:.2f} | Active: {patient.active}",
            f"Teaching category: {patient.triage}",
            f"Appointment: {patient.appointment or 'Not booked'}",
        ])
    print(f"Total records shown: {len(patients)}")
    return len(patients)
