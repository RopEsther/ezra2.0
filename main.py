"main file"


from patient import Patient
from doctor import Doctor
from finance import Finance
from visit import Visit
from records import Records


#PATIENT ACTIONS#
def register_patient():
    print(Patient.add_patient())

def view_patient():
    patient= Patient.find_patient()
    print(patient or "Patient not found")

def book_visit():
    visit = Visit.add_visit()
    if visit:
        print(f"Appointment {visit.visit_id} has been booked successfully.")

def view_bill():
    bill = Finance.find_finance()
    print(bill or "Bill not found")

def pay_installment():
    bill = Finance.find_finance()
    if bill:
        bill.installment()
    else:
        print("Bill not found")


#DOCTOR ACTIONS#
def view_doctor():
    doctor = Doctor.find_doctor()
    print(doctor or "Doctor not found")

def view_patient_history():
    patient = Patient.find_patient()
    if patient is None:
        print("Patient not found")
        return
    history = [visit for visit in Visit.visits if visit.patient == patient]
    Records.print_list("Patient History:", history)


#MANAGEMENT ACTIONS#
def add_doctor():
    print(Doctor.add_doctor())

def add_bill():
    bill = Finance.add_bill()
    if bill:
        print(bill)


###################
PATIENT_MENU = {
    "1": ("Register as a new patient", register_patient),
    "2": ("Change my details", Patient.change_p_details),
    "3": ("Book an appointment", book_visit),
    "4": ("Change appointment", Visit.change_v_details),
    "5": ("View my details", view_patient),
    "6": ("Print my bill", view_bill),
    "7": ("Add an installment", pay_installment),
}

##################
DOCTOR_MENU = {
    "1": ("View my details", view_doctor),
    "2": ("Change my details", Doctor.change_d_details),
    "3": ("View patient history", view_patient_history),
    "4": ("Update an appointment or doc notes", Visit.change_v_details),
}

#################
MANAGEMENT_MENU = {
    "1": ("Add doctor", add_doctor),
    "2": ("Remove doctor", Doctor.remove_doctor),
    "3": ("Add a patient bill", add_bill),
    "4": ("Print patient records", Records.print_patients),
    "5": ("Print doctor records", Records.print_doctors),
    "6": ("Print finance records", Records.print_finances),
    "7": ("Print visit records", Records.print_visits),
    "8": ("Print all records", Records.print_all),
    "9": ("Export all records to a file", Records.export_to_file),
}

def run_menu(title, menu):
    while True:
        print(f"\n****{title}****\n")
        for key, (description, _) in menu.items():
            print(f"{key}. {description}")
        print("0. back to main menu")
        choice = input("Enter your choice: ").strip()
        if choice == "0":
            return
        if choice in menu:
            _, action = menu[choice]
            action()
            input("Press enter to return to the menu...")
        else:
            print("Please enter a valid choice.")

def main():
    print("Welcome to Rejea Healthcare System!")

    roles = {
        "1": ("Patient Menu", PATIENT_MENU),
        "2": ("Doctor Menu", DOCTOR_MENU),
        "3": ("Management Menu", MANAGEMENT_MENU),
    }

    while True:
        print("\nWho do you want to enter as?")
        print("1. Patient\n2. Doctor\n3. Management\n0. Exit")
        role = input("Enter your choice(0,1,2,3): ").strip()

        if role == "0":
            print("Thank you for using Rejea Healthcare System!")
            break

        if role in roles:
            run_menu(*roles[role])
        else:
            print("Please enter a valid choice.")



if __name__ == "__main__":
    main()


