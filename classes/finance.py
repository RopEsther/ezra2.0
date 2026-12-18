"""this file contains the class Finance of the health care system project"""
from patient import Patient

class Finance:
    """class is supposed to represent finance
    attributes: patient details, full hospital bill, cover paid by ins, amount paid by patient
    methods: add bill, calculate insurance cover, calculate outstanding bill, add installment, is fully paid, print bill
    """
    finances = []
    prefix = "FN"
    _next_number = 1
    outstanding_bill = 0

    def __init__(self, patient, hosp_bill):
        if patient is None:
            raise ValueError("patient details is required")
        self.patient = patient
        self.finance_id = None
        self.hosp_bill = hosp_bill
        self.insurance_cover = 0
        self.paid = 0
        self.installments = []

    def __str__(self):
        return (
            f"Finance Id: {self.finance_id}\n"
            f"Patient Details: {self.patient}\n"
            f"total bill: {self.hosp_bill}\n"
            f"insurance cover: {self.insurance_cover}\n"
            f"paid: {sum(self.installments)}\n"
            f"Outstanding Bill: {self.calc_outstanding()}\n"
        )

    @staticmethod
    def data_entry(prompt):
        while True:
            value = int(input(prompt).strip())
            if value:
                return value
            else:
                print("This field cannot be empty.")

    @staticmethod
    def confirm_details(prompt):
        while True:
            ans = input(prompt).strip().lower()
            if ans in ("y", "yes"):
                return True
            if ans in ("n", "no"):
                return False
            print("Please enter yes or no.")

    def calc_insurance(self):
        percentage = int(input("Please enter the percentage paid by insurance(0-100): "))
        if percentage >=0:
            if percentage == 0:
                self.insurance_cover = 0
            elif percentage <= 100:
                self.insurance_cover = round((percentage * int(self.hosp_bill))/100, 2)
                return self.insurance_cover
            else:
                print ("Please enter a valid percentage between 0 and 100")
        else:
            print("Please enter a positive integer")


    def calc_outstanding(self):
        outstanding_bill = self.hosp_bill - self.insurance_cover - sum(self.installments)
        return round(outstanding_bill, 2)

    def installment(self):
        if self.is_fully_paid():
            print("Bill is fully paid")
            return
        inst = float(input("Please enter your installment amount: "))
        self.installments.append(inst)
        print(f"Outstanding Bill: {self.calc_outstanding()}")


    def is_fully_paid(self):
        return self.calc_outstanding() <= 0

    @classmethod
    def generate_id(cls):
        finance_id = f"{cls.prefix}-{cls._next_number:09d}"
        cls._next_number += 1
        return finance_id

    @classmethod
    def find_finance(cls):
        f_id = input("Please enter your bill id no: ").strip().upper()
        for finance in cls.finances:
            if finance.finance_id == f_id:
                return finance
        return None

    @classmethod
    def add_bill(cls):
        patient = Patient.find_patient()
        if patient is None:
            print("Patient does not exist")
            return None

        while True:
                hosp_bill = cls.data_entry("Please enter the patient's hospital bill: ")
                finance = cls(patient, hosp_bill)
                finance.calc_insurance()
                print(finance)

                if cls.confirm_details("\nAre the details entered correct?(yes/no): \n"):
                    finance.finance_id = cls.generate_id()
                    cls.finances.append(finance)
                    return finance

                print("\n Please re-enter your details.\n")






