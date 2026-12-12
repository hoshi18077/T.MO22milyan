class Device:
    def __init__(self, name):
        self.name = name

    def start(self):
        return "Общее действие"

class Phone(Device):
    def __init__(self, name, color):
        super().__init__(name)
        self.color = color


    def start(self):
        return "Телефон включён"

class Laptop(Device):
    def start(self):
        return "Ноутбук включён"


first = Phone("Телефон 3", 'Чёрный')
second = Laptop('Ноутбук 3')

for device in [first, second]:
    print(device.name, device.start())

print(first.color)
