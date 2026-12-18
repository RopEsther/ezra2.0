"""this file contains the class Doctor of the health care system project"""

class Doctor:
    """class is supposed to represent doctor
    attributes: name,reg_no,  reg_date, license, department
    methods: register new doctor, remove doctor, verify license, change details, print d.info 
    """
    doctors = []
    prefix = "GML" #German medical license
    hosp_prefix = "DN"
    _next_number = 1
    def __init__(self, name, registration_date, d_license, phone_number, department):
        self.name = name
        self.registration_number = None
        self.registration_date = registration_date
        self.d_license = d_license
        self.phone_number = phone_number
        self.department = department

    def __str__(self):
        return (
            f"Registration Number: {self.registration_number} \n"
            f"Name of the Doctor: {self.name} \n "
            f"Registration Date: {self.registration_date} \n"
            f"License number: {self.d_license} \n"
            f"Phone number: {self.phone_number} \n"
            f"Department: {self.department}"
        )

    @staticmethod
    def verify_license(d_license):
        parts = str(d_license).upper().split("-")
        return len(parts) == 2 and parts[0] == Doctor.prefix and len(parts[1]) == 10

    @classmethod
    def get_license(cls):
        while True:
            doc_lic = cls.data_entry("Enter doctor license(GML-0000000000): ").upper()
            if cls.verify_license(doc_lic):
                return doc_lic
            print("License is not valid. Please enter again.")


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
        reg = f"{cls.hosp_prefix}-{cls._next_number:05d}"
        cls._next_number += 1
        return reg

    @staticmethod
    def data_entry(prompt):
        while True:
            value = input(prompt).strip()
            if value:
                return value
            print("This field cannot be empty.")

    @classmethod
    def find_doctor(cls):
        d_reg = input("Please enter your doctor registration number: ").strip().upper()
        for doctor in cls.doctors:
            if doctor.registration_number == d_reg:
                return doctor
        return None

    @classmethod
    def add_doctor(cls):
        while True:
            doctor = cls(
                name = cls.data_entry("Enter doctor name:"),
                registration_date = cls.data_entry("Enter doctor registration date(dd/mm/yyyy):"),
                d_license = cls.get_license(),
                department = cls.data_entry("Enter doctor department: "),
                phone_number = cls.data_entry("Enter doctor phone number: "),
            )

            print("\n Please check that the details entered are correct.\n")
            print(doctor)

            if cls.confirm_details("\nAre the details entered correct?(yes/no): \n"):
                doctor.registration_number = cls.generate_reg()
                cls.doctors.append(doctor)
                return str(doctor)

            print("\n Please re-enter your details.\n")


    @classmethod
    def remove_doctor(cls):
        delete_d = cls.find_doctor()
        if delete_d is None:
            print("Doctor does not exist")
            return None
        if cls.confirm_details("Are you sure you want to remove the doctor details?(yes/no): "):
            cls.doctors.remove(delete_d)
            print("Doctor removed")
        return delete_d

    @classmethod
    def change_d_details(cls):
        doctor = cls.find_doctor()
        if doctor is None:
            print("Doctor does not exist")
            return None

        edits = {
            "0" : "I dont want to change anything",
            "1" : "Change name",
            "2" : "Change registration date",
            "3" : "Change d_license",
            "4" : "Change phone number",
            "5" : "Change department"
        }

        updates = []

        while True:
            print("\n This are your current details:\n")
            print(str(doctor))

            print("\nWhich details do you want to change?\n")
            for number, text in edits.items():
                print(f"{number}: {text}")

            choice = input("Please enter your choice(0,1,2,3,4,5): ")
            if choice == "0":
                break
            elif choice == "1":
                doctor.name = input("Please enter your name: ")
            elif choice == "2":
                doctor.registration_date = input("Please enter your registration date(dd/mm/yyyy): ")
            elif choice == "3":
                doctor.d_license = input("Please enter your license: ")
            elif choice == "4":
                doctor.phone_number = input("Please enter your phone number: ")
            elif choice == "5":
                doctor.department = input("Please enter your department: ")
            else:
                print("Please enter a valid choice.")
                continue

            updates.append(edits[choice])

        print("\n Here are your new details:\n")
        print(doctor)
        print(f"total changes: {len(updates)}")
        print(f"updates: {', '.join(updates) or 'none'}")

        return doctor




