"""this file contains the class Visit of the health care system project"""
from patient import Patient
from doctor import Doctor
from datetime import datetime

class Visit:
    """class is supposed to represent visit history of a patient
    attributes: patient details, date of visit, doctor details, type of visit (for example consultation, surgical, checkup)
    methods:  add visit, change details, reschedule, cancel, doctor notes, print v.info
    """
    visits = []
    prefix = "V"
    _next_number = 1

    def __init__(self, patient, doctor, date, v_type, status):
        self.visit_id = None
        self.patient = patient
        self.doctor = doctor
        self.date = date
        self.v_type = v_type
        self.doc_notes = None
        self.status = status

    def __str__(self):
        return (
            f"Visit ID: {self.visit_id}\n"
            f"Patient details: {self.patient}\n"
            f"Doctor details: {self.doctor}\n"
            f"Visit_date: {self.date}\n"
            f"Visit Type: {self.v_type}\n"
            f"Status: {self.status}\n"
            f"Visit Notes: {self.doc_notes}\n"
        )

    @classmethod
    def add_visit(cls):
        patient = Patient.find_patient()
        doctor = Doctor.find_doctor()
        if patient is None or doctor is None:
            print("Please enter patient details and doctor details first.")
            return None

        while True:
            visit = cls(patient, doctor, cls.check_date(), cls.data_entry("Appointment type: "), cls.check_status())
            print(visit)

            if cls.confirm_details("\nAre the details entered correct?(yes/no): \n"):
                visit.visit_id = cls.generate_id()
                cls.visits.append(visit)
                return visit


    @classmethod
    def check_status(cls):
        statuses = ["upcoming", "ongoing", "finished", "cancelled"]
        while True:
            status = input("Please enter the appointment status(upcoming/ongoing/finished/cancelled): ")
            if status in statuses:
                return status
            print("That is not a valid status.Try again. ")

    @classmethod
    def check_date(cls):
        while True:
            text = cls.data_entry("Appointment date(dd/mm/yyyy): ")
            try:
                datetime.strptime(text, "%d/%m/%Y")
                return text
            except ValueError:
                print("Please use the format(dd/mm/yyyy): ")

    @classmethod
    def generate_id(cls):
        visit_id = f"{cls.prefix}-{cls._next_number:09d}"
        cls._next_number += 1
        return visit_id

    @staticmethod
    def data_entry(prompt):
        while True:
            value = input(prompt).strip()
            if value:
                return value
            else:
                print("This field cannot be empty.")

    @classmethod
    def is_doctor(cls):
        doc_id = input("Please enter your doctor registration number: ").strip().upper()
        for doctor in Doctor.doctors:
            if doctor.registration_number == doc_id:
                return True
        return False

    @classmethod
    def doc_data_entry(cls):
        if not cls.is_doctor():
            print("Access denied. Doctors only.")
            return None
        return cls.data_entry("Visit notes: ")

    @staticmethod
    def confirm_details(prompt):
        while True:
            ans = input(prompt).strip().lower()
            if ans in ("y", "yes"):
                return True
            if ans in ("n", "no"):
                return False
            print("Please enter yes or no.")

    @classmethod
    def find_visit(cls):
        v_id = input("Please enter the visit ID: ").strip().upper()
        for visit in cls.visits:
            if visit.visit_id == v_id:
                return visit
        return None

    @classmethod
    def change_v_details(cls):
        visit = cls.find_visit()
        if visit is None:
            print("Appointment does not exist")
            return None

        edits = {
            "0": "I dont want to change anything",
            "1": "Change patient details",
            "2": "Change doctor details",
            "3": "Change date of appointment",
            "4": "Change appointment type",
            "5": "Change doctor notes",
            "6": "Change appointment status",
        }

        updates = []

        while True:
            print("\n This are the current appointment details:\n")
            print(visit)
            print("\nWhich details do you want to change?\n")
            for number, text in edits.items():
                print(f"{number}: {text}")

            choice = input("Please enter your choice(0,1,2,3,4,5,6): ")
            if choice == "0":
                break
            elif choice == "1":
                visit.patient = Patient.find_patient()
            elif choice == "2":
                visit.doctor = Doctor.find_doctor()
            elif choice == "3":
                visit.date = cls.check_date()
            elif choice == "4":
                visit.v_type = input("Please enter the appointment type: ")
            elif choice == "5":
                notes = cls.doc_data_entry()
                if notes is None:
                    continue
                visit.doc_notes = notes
            elif choice == "6":
                visit.status = cls.check_status()
            else:
                print("Please enter a valid choice.")
                continue

            updates.append(edits[choice])

        print("\n Here are the new appointment details:\n")
        print(visit)
        print(f"total changes: {len(updates)}")
        print(f"updates: {', '.join(updates) or 'none'}")

        return visit





