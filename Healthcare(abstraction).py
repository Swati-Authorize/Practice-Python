from abc import ABC, abstractmethod

class Diagnosis (ABC):

    @abstractmethod
    def diagnose(self):
        pass

class BloodTest(Diagnosis):

    def diagnose(self):
        return "Analyzing blood samples..."
    
class XRay(Diagnosis):

    def diagnose(self):
        return "Analyzing X-ray images..."
    
tests = [BloodTest(), XRay()]

for test in tests:
    print(test.diagnose())