class Patient:
    def calculate_bill(self):
        pass

class InPatient(Patient):
    def calculate_bill(self):
        return "Bill = Room Charges + Treatment Charges"
    
class OutPatient(Patient):
    def calculate_bill(self):
        return "Bill = Consultationfee "
    
class EmergencyPatient(Patient):
    def calculate_bill(self):
        return "Bill = Emergency Charges + Treatment Charges"
    
patients = [InPatient(), OutPatient(), EmergencyPatient()]

for patient in patients:
    print(patient.calculate_bill())