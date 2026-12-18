# Rejea Healthcare System

A command-line healthcare management system written in Python. It lets patients, doctors and hospital management register, book appointments, manage bills and view records through simple text menus.

## Features

**Patients**
- Register as a new patient (details are checked and confirmed before saving)
- Change personal details
- Book and change appointments
- View personal details
- View a bill and pay it in installments

**Doctors**
- View and change personal details
- View a patient's visit history
- Update appointments and add visit notes (doctors only, verified by registration number)

**Management**
- Add and remove doctors
- Create patient bills, with the insurance cover calculated from a percentage
- Print patient, doctor, finance and visit records, or all records at once

## Project structure

| File | Purpose |
|------|---------|
| `main.py` | User interface: welcome screen, role selection and menus |
| `patient.py` | `Patient` class: registration, age calculation, finding and editing patients |
| `doctor.py` | `Doctor` class: registration, license check, finding, editing and removing doctors |
| `visit.py` | `Visit` class: booking, rescheduling, status and doctor notes |
| `finance.py` | `Finance` class: bills, insurance cover, installments and outstanding balance |
| `records.py` | `Records` class: read-only printing of all stored records |

## Requirements

- Python 3.8 or newer
- No external libraries (only the standard library is used)

## How to run

1. Put all six `.py` files in the same folder.
2. Open a terminal in that folder.
3. Run:

```
python main.py
```

On some systems the command is `python3 main.py`.

## How to use it

When the program starts, choose a role:

```
1. Patient
2. Doctor
3. Management
0. Exit
```

Each role opens its own menu. After every action you are returned to that menu, and option `0` takes you back to the role selection.

### Suggested first run

Some actions depend on others, so try them in this order:

1. **Management → Add doctor**, and note the doctor registration number.
2. **Patient → Register as a new patient**, and note the patient registration number.
3. **Patient → Book an appointment**, using both registration numbers.
4. **Management → Add a patient bill**, and note the bill ID.
5. **Patient → Print my bill**, then **Add an installment**.
6. **Doctor → Update an appointment or doc notes**, to add visit notes.
7. **Management → Print all records**.

## ID and input formats

| Item | Format | Example |
|------|--------|---------|
| Patient registration number | `PN-` + 5 digits | `PN-00001` |
| Doctor registration number | `DN-` + 5 digits | `DN-00001` |
| Visit ID | `V-` + 9 digits | `V-000000001` |
| Bill ID | `FN-` + 9 digits | `FN-000000001` |
| Doctor license | `GML-` + 10 characters | `GML-0000000000` |
| Dates | `dd/mm/yyyy` | `25/12/1990` |

Visit status can be `upcoming`, `ongoing`, `finished` or `cancelled`.

## Known limitations

- **Data is not saved.** All records are kept in memory and are lost when the program closes.
- **No login system.** Anyone can open the Doctor or Management menu. Only adding visit notes asks for a doctor registration number.
- **Basic validation.** The license check only verifies the format, not whether the license is real.

## Ideas for future improvements

- Save and load data using JSON files or a SQLite database
- Add password protection for the Doctor and Management menus
- Check that patients can only change their own appointments
- Add automated tests
