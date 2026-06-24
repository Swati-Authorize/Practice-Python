from abc import ABC, abstractmethod

class Treatment(ABC):

    @abstractmethod
    def calculate_cost(self):
        pass


class Consultation(Treatment):

    def __init__(self, doctor_fee):
        self.doctor_fee = doctor_fee

    def calculate_cost(self):
        return self.doctor_fee


class Surgery(Treatment):

    def __init__(self, surgeon_fee, operation_theater_fee):
        self.surgeon_fee = surgeon_fee
        self.operation_theater_fee = operation_theater_fee

    def calculate_cost(self):
        return self.surgeon_fee + self.operation_theater_fee


class LabTest(Treatment):

    def __init__(self, test_fee):
        self.test_fee = test_fee

    def calculate_cost(self):
        return self.test_fee


consultation = Consultation(500)

surgery = Surgery(10000, 5000)

lab = LabTest(1200)

print("Consultation Cost:", consultation.calculate_cost())
print("Surgery Cost:", surgery.calculate_cost())
print("Lab Test Cost:", lab.calculate_cost())
