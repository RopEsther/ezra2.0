from datetime import date, datetime
"""this file contains the class Patient of the health care system project"""

class Patient:
    """class is supposed to represent patient
    attributes: name, dob, gender, reg_no, ins_no, phone_number, registration_number
    methods: register new patient, calculate age, change details, print p.info, automatically assign reg_no to new patient
    """
    prefix = "PN"
    patients=[]
    _next_number = 1

    def __init__(self, name, date_of_birth, gender, phone_number, insurance_number):
        self.name = name
        self.date_of_birth = date_of_birth
        self.gender = gender
        self.phone_number = phone_number
        self.registration_number = None
        self.insurance_number = insurance_number

    def __str__(self):
        reg_no = self.registration_number #will be assigned after patient has confirmed their details
        return(
            f"Registration number: {reg_no} \n" 
            f"Patient Name: {self.name} \n" 
            f"Date of Birth: {self.date_of_birth} \n"
            f"Age: {self.calc_age(self.date_of_birth)} \n"
            f"Gender: {self.gender} \n" 
            f"Phone Number: {self.phone_number} \n" 
            f"Insurance Number: {self.insurance_number}"
        )

    @staticmethod
    def ver_dob(prompt):
        while True:
            try:
                dob = datetime.strptime(input(prompt).strip(), "%d/%m/%Y").date()
            except ValueError:
                print("Please enter a valid date of birth(dd/mm/yyyy): ")
                continue
            if dob <= date.today():
                return dob
            print("Date of birth cannot be in the future.")

    @staticmethod
    def data_entry(prompt):
        while True:
            value = input(prompt).strip()
            if value:
                return value
            else:
                print("This field cannot be empty.")

    @staticmethod
    def calc_age(date_of_birth):
        current = date.today()
        age = current.year - date_of_birth.year-((current.month, current.day) < (date_of_birth.month, date_of_birth.day))
        return age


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
    def generate_reg(cls):
        reg = f"{cls.prefix}-{cls._next_number:05d}"
        cls._next_number += 1
        return reg

    @classmethod
    def add_patient(cls):
        while True:
            patient = cls(
                name = cls.data_entry("Please enter your first and last name: "),
                date_of_birth = cls.ver_dob("Please enter your date of birth(dd/mm/yyyy): "),
                gender = cls.data_entry("Please enter your gender: "),
                phone_number = cls.data_entry("Please enter your phone number: "),
                insurance_number = cls.data_entry("Please enter your insurance number: "),
            )

            print("\n Please check that the details entered are correct.\n")
            print(patient)

            if cls.confirm_details("\nAre the details entered correct?(yes/no): \n"):
                patient.registration_number = cls.generate_reg()
                cls.patients.append(patient)
                return str(patient)

            print("\n Please re-enter your details.\n")


    @classmethod
    def find_patient(cls):
        p_reg = input("Please enter your patient registration number: ").strip().upper()
        for patient in cls.patients:
            if patient.registration_number == p_reg:
                return patient
        return None

    @classmethod
    def change_p_details(cls):
        patient = cls.find_patient()
        if patient is None:
             print("Patient does not exist")
             return None

        edits = {
            "0": "I dont want to change anything",
            "1": "Change name",
            "2": "Change date of birth",
            "3": "Change gender",
            "4": "Change phone number",
            "5": "Change insurance number"
        }

        updates = []

        while True:
            print("\n This are your current details:\n")
            print(patient)
            print("\nWhich details do you want to change?\n")
            for number, text in edits.items():
                print(f"{number}: {text}")

            choice = input("Please enter your choice(0,1,2,3,4,5): ")
            if choice == "0":
                break
            elif choice == "1":
                patient.name = input("Please enter your name: ")
            elif choice == "2":
                patient.date_of_birth = cls.ver_dob("Please enter your date_of_birth(dd/mm/yyyy): ")
            elif choice == "3":
                patient.gender = input("Please enter your gender: ")
            elif choice == "4":
                patient.phone_number = input("Please enter your phone number: ")
            elif choice == "5":
                patient.insurance_number = input("Please enter your insurance number: ")
            else:
                print("Please enter a valid choice.")
                continue

            updates.append(edits[choice])

        print("\n Here are your new details:\n")
        print(patient)
        print(f"total changes: {len(updates)}")
        print(f"updates: {', '.join(updates) or 'none'}")

        return patient
