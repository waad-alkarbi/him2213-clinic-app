# UAE Clinic Appointment and Patient Triage System

HIM 2213 Intermediate Programming, CRN 12794.
Project team named in the supplied application: Salma-Yanoof and Waad-alkarbi.

## Purpose

A Python console demonstration for registering fictional patients, organizing appointments, and assigning manually selected educational priority labels. It uses UAE time (UTC+4) and AED fees. It is a classroom simulation and does not provide medical advice. Never enter real patient information.

## Run

Use Python 3.8 or newer. No external packages are required. Keep all four Python files and clinic_records.csv in the same folder, then run:

```sh
python3 -u main.py
```

On Windows, `python main.py` also works. In Replit, import the repository and run the same command in Shell. The included .replit file sets the console run command.

## Menu

1. Register a fictional patient with an automatically generated demonstration ID.
2. View all records.
3. Search by exact fake ID or part of a name.
4. Display records sorted by name, age, triage, or appointment.
5. Book or reschedule a future UAE-time appointment.
6. Assign a classroom category: ROUTINE, SOON, or URGENT.
7. Cancel an appointment after typing YES.
0. Exit.

Appointment slots run daily from 09:00 through 16:30 in half-hour intervals, with one record per slot. Booking rejects past times and occupied slots. Consultation fees are collected at registration; the booking menu does not edit fees.

## Files

- main.py: startup, main menu, patient selection, and applying saved changes.
- salma_yanoof_functions.py: Patient class, validated input, registration, and demonstration records.
- waad_alkarbi_functions.py: CSV loading/saving, lookup, searching, and sorting.
- member3_functions.py: console output, appointment validation/booking, and educational categories. The supplied file contains a third-member placeholder; actual ownership has not been established.
- clinic_records.csv: three explicitly fictional demonstration records.
- prompt_log.txt: available AI-assistance record and disclosure of unavailable Replit history.

## Course concepts and locations

| Concept | File and function |
| --- | --- |
| int, float, str, bool | salma_yanoof_functions.py: Patient.__init__, read_integer, read_fee |
| Strings and methods | salma_yanoof_functions.py: read_text, next_fake_id; waad_alkarbi_functions.py: search_records |
| if, elif, else | main.py: main; waad_alkarbi_functions.py: sort_records |
| for loop | member3_functions.py: display_records; waad_alkarbi_functions.py: load_records |
| while loop | main.py: main; salma_yanoof_functions.py: read_integer |
| Lists | salma_yanoof_functions.py: create_demo_patients; waad_alkarbi_functions.py: load_records |
| Dictionaries | salma_yanoof_functions.py: Patient.to_dict; member3_functions.py: assign_triage |
| Functions with parameters and return values | read_integer, register_patient, load_records, search_records, sort_records, book_appointment |
| try and except | salma_yanoof_functions.py: read_integer, read_fee; waad_alkarbi_functions.py: load_records, save_records |
| File input/output | waad_alkarbi_functions.py: load_records, save_records |
| Advanced: tuples and sets | salma_yanoof_functions.py: EMIRATES and TRIAGE_LEVELS used by Patient.__init__; waad_alkarbi_functions.py: load_records uses seen_ids and occupied_slots sets |
| Advanced: searching and sorting | waad_alkarbi_functions.py: search_records, find_patient_by_id, sort_records |
| Advanced: classes and objects | salma_yanoof_functions.py: Patient.__init__, Patient.to_dict, create_demo_patients |

## Storage

The app loads clinic_records.csv beside main.py. If absent, it creates three fictional records. Accepted changes are saved through a temporary file and atomic replacement before updating the active in-memory records. An invalid existing CSV stops startup rather than silently dropping rows. The CSV is plain text and is intended only for fictional demonstrations.

## Verification and provenance

An assistant review on 30 November 2026 checked CSV loading and round-trip saving, name and ID searches, sorting, invalid age and fee recovery, invalid ID rejection, future booking, double-booking rejection, category assignment, malformed CSV rejection, and an invalid-menu/view/exit console session. These checks passed. They are assistant checks and do not constitute historical team testing evidence or complete end-to-end coverage.

The four Python files and CSV were supplied in project.zip and retained unchanged. This README, prompt_log.txt, .gitignore, and .replit were prepared with Codex assistance. The original Replit prompts and individual contribution history were not supplied. File names are not proof of authorship.

The HIM2213 assignment requires a team-written README without AI. This AI-assisted README is a draft for the team to replace in its own words before submitting under that requirement. Each member must contribute using their own GitHub account; an upload does not recreate earlier individual commits.
