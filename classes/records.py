"""
this file contains the class Records of the health care system project
"""
from patient import Patient
from doctor import Doctor
from finance import Finance
from visit import Visit
from datetime import datetime

class Records:
    """class is supposed to hold lists of records for all patients, doctors, visits, finance
    read only
    """

    @staticmethod
    def print_list(title, items):
        print(f"{title}:")
        if not items:
            print("No records found")
            return
        for number, item in enumerate(items, start=1):
            print(f"Record No.{number}")
            print(item)

    @classmethod
    def print_patients(cls):
        cls.print_list("Patient Records", Patient.patients)

    @classmethod
    def print_doctors(cls):
        cls.print_list("Doctor Records", Doctor.doctors)

    @classmethod
    def print_finances(cls):
        cls.print_list("Finance Records", Finance.finances)

    @classmethod
    def print_visits(cls):
        cls.print_list("Visit Records", Visit.visits)


    @classmethod
    def print_all(cls):
        cls.print_patients()
        cls.print_doctors()
        cls.print_finances()
        cls.print_visits()

    @classmethod
    def export_to_file(cls, filename="records_export.txt"):
        sections = [
            ("Patient Records", Patient.patients),
            ("Doctor Records", Doctor.doctors),
            ("Finance Records", Finance.finances),
            ("Visit Records", Visit.visits),
        ]
        try:
            with open(filename, "w", encoding="utf-8") as file:
                file.write(f"Rejea Healthcare System export - {datetime.now():%d/%m/%Y %H:%M:%S}\n\n")
                for title, items in sections:
                    file.write(f"{title}:\n")
                    if not items:
                        file.write("No records found\n")
                        continue
                    for number, item in enumerate(items, start=1):
                        file.write(f"Record No.{number}\n{item}\n")
            print(f"Record Exported to {filename}")
        except OSError as error:
            print(f"Could not write to file: {error}")
