class Machine:
    def operate(self):
        pass

class CNCMachine(Machine):
    def operate(self):
        print("CNC Machine is cutting metal components.")

class weldingMachine(Machine):
    def operate(self):
        print("Welding Machine is welding metal parts.")

class PackagingMachine(Machine):
    def operate(self):
        print("Packaging Machine is packaging finished goods.")

machines = [CNCMachine(), weldingMachine(), PackagingMachine()]

for machine in machines:
    machine.operate()