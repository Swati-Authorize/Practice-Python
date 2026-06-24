class Machine:
    def __init__(self, machine_id):
        self.machine_id = machine_id
        
    def start(self):
        print(f"Machine {self.machine_id} started.")

class CNCMachine(Machine):
    def cut_material(self):
        print("cutting metal components")


class PackagingMachine(Machine):
    def package_product(self):
        print("Packaging finished goods")

cnc = CNCMachine("CNC101")
cnc.start()
cnc.cut_material()

print()

pack = PackagingMachine("PKG202")
pack.start()
pack.package_product()
    