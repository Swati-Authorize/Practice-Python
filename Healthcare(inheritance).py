class MedicalEmployee:
    def __init__(self, emp_id, name, department):
        self.emp_id = emp_id
        self.name = name
        self.department = department

    def employee_details(self):
        print(f"ID: {self.emp_id}")
        print(f"Name:{self.name}")
        print(f"Department: {self.department}")

class Doctor(MedicalEmployee):
    def prescribe(self):
        print(f"Dr. {self.name} is prescribing medication.")

class Pharmacist(MedicalEmployee):
    def dispense(self):
        print(f" {self.name} is dispensing medication.")

class LabTechnician(MedicalEmployee):
    def perform_tests(self):
        print(f"{self.name} is performing lab tests.")

doctor = Doctor(101, "swati", "cardiology")
pharmacist = Pharmacist(102, "neha", "Pharmacy")
technician = LabTechnician(103, "rohan", "Laboratory")

doctor.employee_details()
doctor.prescribe()

print()

pharmacist.employee_details()
pharmacist.dispense()

print()

technician.employee_details()
technician.perform_tests()