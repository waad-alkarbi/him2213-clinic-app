"""Salma-Yanoof: patient objects, fake UAE data, and safe console input."""

import math
import re


EMIRATES = (
    "Abu Dhabi", "Dubai", "Sharjah", "Ajman", "Umm Al Quwain",
    "Ras Al Khaimah", "Fujairah",
)
TRIAGE_LEVELS = ("NOT ASSESSED", "ROUTINE", "SOON", "URGENT")


class Patient:
    # Create a validated, strictly fictional patient record.
    def __init__(self, patient_id, name, age, emirate, fee=150.0,
                 triage="NOT ASSESSED", appointment="", active=True):
        if not re.fullmatch(r"784-0000-\d{7}-0", patient_id):
            raise ValueError("Only fake IDs in the form 784-0000-0000001-0 are allowed.")
        name = " ".join(name.strip().split())
        if not 2 <= len(name) <= 60 or not all(
            character.isalpha() or character in " -'" for character in name
        ):
            raise ValueError("Use a fictional name with 2–60 letters and spaces.")
        if type(age) is not int or not 0 <= age <= 120:
            raise ValueError("Age must be a whole number from 0 to 120.")
        if emirate not in EMIRATES:
            raise ValueError("Select one of the seven UAE emirates.")
        fee = float(fee)
        if not math.isfinite(fee) or not 0 <= fee <= 10000:
            raise ValueError("Fee must be between AED 0 and AED 10,000.")
        if triage not in TRIAGE_LEVELS:
            raise ValueError("Unrecognized educational triage category.")
        if type(active) is not bool:
            raise ValueError("Active must be True or False.")
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.emirate = emirate
        self.fee = fee
        self.triage = triage
        self.appointment = appointment
        self.active = active

    # Convert this object into a dictionary suitable for CSV storage.
    def to_dict(self):
        return {
            "patient_id": self.patient_id,
            "name": self.name,
            "age": self.age,
            "emirate": self.emirate,
            "fee": f"{self.fee:.2f}",
            "triage": self.triage,
            "appointment": self.appointment,
            "active": str(self.active),
        }


# Read a trimmed, nonblank string; let the main menu handle EOF and Ctrl+C.
def read_text(prompt):
    while True:
        try:
            value = input(prompt).strip()
            if not value:
                print("This entry cannot be blank. Please try again.")
            else:
                return value
        except UnicodeError:
            print("That text could not be read. Please try again.")


# Keep asking until a whole number within the inclusive range is entered.
def read_integer(prompt, minimum, maximum):
    while True:
        try:
            number = int(read_text(prompt))
            if minimum <= number <= maximum:
                return number
            print(f"Enter a whole number from {minimum} to {maximum}.")
        except ValueError:
            print("Enter a whole number, not letters or decimals.")


# Keep asking until a finite AED amount with at most two decimals is entered.
def read_fee(prompt):
    while True:
        try:
            text = read_text(prompt)
            if not re.fullmatch(r"\d+(\.\d{1,2})?", text):
                raise ValueError
            fee = float(text)
            if math.isfinite(fee) and 0 <= fee <= 10000:
                return fee
            print("Enter an amount from AED 0 to AED 10,000.")
        except (ValueError, OverflowError):
            print("Enter an amount such as 150 or 150.50, with no currency symbol.")


# Allocate a new demonstration ID without requesting a real Emirates ID.
def next_fake_id(patients):
    highest_number = max(
        (int(patient.patient_id.split("-")[2]) for patient in patients),
        default=0,
    )
    if highest_number >= 9999999:
        raise ValueError("The demonstration ID range is full.")
    return f"784-0000-{highest_number + 1:07d}-0"


# Collect fictional registration details and return a new patient object.
def register_patient(patients):
    print("\nFICTIONAL DATA ONLY. Do not enter real patient details.")
    while True:
        name = read_text("Fictional UAE name: ")
        try:
            Patient("784-0000-0000001-0", name, 0, "Dubai")
            break
        except ValueError as error:
            print(error)
    age = read_integer("Fictional age (0–120): ", 0, 120)
    for number, emirate in enumerate(EMIRATES, start=1):
        print(f"{number}. {emirate}")
    emirate_index = read_integer("Emirate (1–7): ", 1, 7) - 1
    fee = read_fee("Consultation fee (AED): ")
    return Patient(next_fake_id(patients), name, age, EMIRATES[emirate_index], fee)


# Return clearly fictional UAE examples for a newly created CSV file.
def create_demo_patients():
    return [
        Patient("784-0000-0000001-0", "Aisha Al Noor Demo", 28, "Dubai", 150.0),
        Patient("784-0000-0000002-0", "Omar Al Amal Demo", 42, "Abu Dhabi", 175.5),
        Patient("784-0000-0000003-0", "Maryam Al Sahel Demo", 19, "Sharjah", 120.0),
    ]
