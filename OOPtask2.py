class car:
    def __init__(self, name, model):
        self.name = name
        self.model = model

    def drive(self):
        print("Driving the car")

    def show_info(self):
        print(f"{self.name} {self.model}")


class battery:
    def __init__(self, CurrentCharge):
        self.CurrentCharge = CurrentCharge

    def charge(self):
        print("Battery is charging")

    def check_range(self):
        print(100 - self.CurrentCharge)


class ElectricCar(car, battery):
    def __init__(self, name, model, CurrentCharge):
        car.__init__(self, name, model)
        battery.__init__(self, CurrentCharge)

    def drive(self):
        return "Driving the car"

    def show_info(self):
        return f"{self.name} {self.model}"

    def check_range(self):
        return 100 - self.CurrentCharge
    
    

