from abc import ABC, abstractmethod

class Machine(ABC):

    @abstractmethod
    def operate(self):
        pass


class CNC(Machine):

    def operate(self):
        print("Cutting metal components...")

class Packaging(Machine):

    def operate(self):
        print("packaging finished products...")

machines = [CNC(), Packaging()]

for machine in machines:
    machine.operate()