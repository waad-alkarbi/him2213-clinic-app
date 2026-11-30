"""Python-only UAE Clinic Appointment & Patient Triage console application.

Run with: python3 main.py
Team: Salma-Yanoof and Waad-alkarbi.
Uses only Python's standard library and strictly fictional demonstration data.
"""

from copy import deepcopy
from pathlib import Path

from salma_yanoof_functions import create_demo_patients, read_text, register_patient
from waad_alkarbi_functions import (
    find_patient_by_id, load_records, save_records, search_records, sort_records,
)
from member3_functions import (
    assign_triage, book_appointment, display_clinic_overview,
    display_records, display_welcome,
)


DATA_FILE = Path(__file__).resolve().with_name("clinic_records.csv")


# Ask for an exact demonstration ID and return the matching patient object.
def select_patient(patients):
    patient_id = read_text("Fake patient ID (784-0000-0000001-0): ")
    patient = find_patient_by_id(patients, patient_id)
    if patient is None:
        print("No record has that ID. Use Search to find the correct fake ID.")
    return patient


# Run the main menu, applying changes only when they are safely saved to CSV.
def main():
    display_welcome()
    try:
        if DATA_FILE.exists():
            patients = load_records(DATA_FILE)
        else:
            patients = create_demo_patients()
            if not save_records(patients, DATA_FILE):
                print("Startup stopped because records cannot be saved.")
                return
            print("Created three fictional UAE example records.")
    except (ValueError, OSError) as error:
        print(error)
        print("Startup stopped safely. The original CSV has not been changed.")
        print("Correct its contents or move it aside before restarting.")
        return

    print(f"Loaded {len(patients)} records from {DATA_FILE.name}.")
    running = True
    while running:
        display_clinic_overview(patients)
        print("\nMAIN MENU / CHOOSE YOUR NEXT STEP")
        print("-" * 72)
        print("PATIENT DESK")
        print("  1. Register fictional patient")
        print("  2. View all records")
        print("  3. Search by ID or name")
        print("  4. Sort records")
        print("\nVISITS & TEACHING")
        print("  5. Book / reschedule appointment")
        print("  6. Assign educational triage category")
        print("  7. Cancel appointment")
        print("\n  0. Exit (accepted changes are already saved)")
        print("-" * 72)
        try:
            choice = read_text("Choose (0–7): ").upper()
            candidate_patients = deepcopy(patients)
            changed = False

            if choice == "1":
                candidate_patients.append(register_patient(candidate_patients))
                changed = True
            elif choice == "2":
                display_records(patients)
            elif choice == "3":
                query = read_text("Enter an exact fake ID or part of a fictional name: ")
                display_records(search_records(patients, query))
            elif choice == "4":
                sort_by = read_text("Sort by NAME, AGE, TRIAGE, or APPOINTMENT: ").lower()
                display_records(sort_records(patients, sort_by))
            elif choice in ("5", "6", "7"):
                patient = select_patient(candidate_patients)
                if patient is not None:
                    if choice == "5":
                        changed = book_appointment(patient, candidate_patients)
                    elif choice == "6":
                        changed = assign_triage(patient)
                    elif not patient.appointment:
                        print("This patient has no appointment to cancel.")
                    else:
                        confirmation = read_text("Cancel appointment? Type YES to confirm: ")
                        if confirmation.upper() == "YES":
                            patient.appointment = ""
                            changed = True
                        else:
                            print("Cancellation skipped.")
            elif choice == "0":
                running = False
                print("Goodbye. All accepted changes have already been saved.")
            else:
                print("Invalid menu choice. Enter a number from 0 to 7.")

            if changed:
                if save_records(candidate_patients, DATA_FILE):
                    patients = candidate_patients
                    print("Change saved automatically to clinic_records.csv.")
                else:
                    print("Change was NOT applied. Fix the file access problem and retry.")
        except (ValueError, OverflowError) as error:
            print(f"Invalid entry: {error}")
        except (EOFError, KeyboardInterrupt):
            print("\nSession ended safely. Any unfinished entry was discarded.")
            print("Previously accepted changes are already saved.")
            running = False
        except OSError as error:
            print(f"Input/output error: {error}. Returning to the menu.")


if __name__ == "__main__":
    main()
