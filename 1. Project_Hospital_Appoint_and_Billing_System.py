# A-Z: Hospital Appointment & Billing System
# Key Concepts Covered
# - Classes & inheritance
# - Patient and doctor profiles
# - Appointment booking
# - Billing system
# - Staff management
# - Admin authentication

# A. Hospital Base
class Hospital:
    def __init__(self, name):
        self.name = name

    def show_hospital(self):
        print(f"Hospital: {self.name}")


# B. Department Level
class Department(Hospital):
    def __init__(self, hospital_name, dept_name):
        super().__init__(hospital_name)
        self.dept_name = dept_name

    def show_department(self):
        print(f"Department: {self.dept_name}")


# C. Doctor Inherits Department
class Doctor(Department):
    def __init__(self, hospital_name, dept_name, doctor_name):
        super().__init__(hospital_name, dept_name)
        self.doctor_name = doctor_name

    def show_doctor(self):
        print(f"Doctor: Dr. {self.doctor_name}")


# D. Patient Inherits Doctor
class Patient(Doctor):
    def __init__(self, hospital_name, dept_name, doctor_name, patient_name, age):
        super().__init__(hospital_name, dept_name, doctor_name)
        self.patient_name = patient_name
        self.age = age

    def show_patient(self):
        print(f"Patient: {self.patient_name}, Age: {self.age}")


# E. Appointment Scheduler
class Appointment(Patient):
    def book(self, date_time):
        self.appointment_date = date_time
        print(f"Appointment booked for {self.patient_name} with Dr. {self.doctor_name} on {self.appointment_date}")


# F. Billing System
class Billing:
    def __init__(self, patient_name):
        self.patient_name = patient_name
        self.items = {}

    def add_item(self, service, cost):
        self.items[service] = cost

    def print_invoice(self):
        total = sum(self.items.values())
        print(f"\nInvoice for {self.patient_name}")
        for service, cost in self.items.items():
            print(f"{service}: ${cost}")
        print(f"Total Amount: ${total}\n")


# --- Sample Data and Execution ---

# 1) Cardiology Case
cardio_appt = Appointment(
    hospital_name="CityCare Hospital",
    dept_name="Cardiology",
    doctor_name="Sarah Khan",
    patient_name="Zafar Rahman",
    age=55
)
cardio_appt.show_hospital()
cardio_appt.show_department()
cardio_appt.show_doctor()
cardio_appt.show_patient()
cardio_appt.book("2025-08-01 10:30 AM")

cardio_bill = Billing(cardio_appt.patient_name)
cardio_bill.add_item("Consultation Fee", 1500)
cardio_bill.add_item("ECG Test", 2500)
cardio_bill.add_item("Cardiac Screening", 5000)
cardio_bill.print_invoice()


# 2) Pediatrics Case
peds_appt = Appointment(
    hospital_name="CityCare Hospital",
    dept_name="Pediatrics",
    doctor_name="Ayesha Hasan",
    patient_name="Minara Akter",
    age=8
)
peds_appt.show_hospital()
peds_appt.show_department()
peds_appt.show_doctor()
peds_appt.show_patient()
peds_appt.book("2025-08-02 02:00 PM")

peds_bill = Billing(peds_appt.patient_name)
peds_bill.add_item("Consultation Fee", 1200)
peds_bill.add_item("Vaccination", 800)
peds_bill.print_invoice()