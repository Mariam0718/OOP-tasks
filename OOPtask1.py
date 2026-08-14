class Garage:
    def __init__(self,capacity,total_cars,parked_cars,available_spots):
        self.__capacity = capacity
        self.__available_spots = available_spots
        self.total_cars = total_cars
        self.parked_cars = parked_cars
        
    def add_car(self,car):
        if car in self.total_cars:
            print('car is already in the garage')
        else:
            self.total_cars.append(car)
            self.parked_cars +=1
            self.__available_spots -= 1
    def remove_car(self,car):
        if car in self.total_cars :
            self.total_cars.remove(car)
            self.__available_spots -=1
        else:
            print("cannot find the car")
    def display_available_spots(self):
        return self.__available_spots
        
        
