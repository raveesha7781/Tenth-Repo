# 1st question
class Elevator:
    def __init__(self, bottom_floor, top_floor):
        self.bottom_floor = bottom_floor
        self.top_floor = top_floor
        self.current_floor = bottom_floor

    def floor_up(self):
        if self.current_floor < self.top_floor:
            self.current_floor += 1
            print(f"Elevator moved up to floor {self.current_floor}")

    def floor_down(self):
        if self.current_floor > self.bottom_floor:
            self.current_floor -= 1
            print(f"Elevator moved down to floor {self.current_floor}")

    def go_to_floor(self, floor):
        while self.current_floor < floor:
            self.floor_up()
        while self.current_floor > floor:
            self.floor_down()

if __name__ == "__main__":
    elevator = Elevator(1, 10)

    elevator.go_to_floor(5)
    elevator.go_to_floor(1)

#2nd Question
class Building:
    def __init__(self, bottom_floor, top_floor, elevator_count):
        self.bottom_floor = bottom_floor
        self.top_floor = top_floor
        self.elevators = []

        for i in range(elevator_count):
            self.elevators.append(Elevator(bottom_floor, top_floor))

    def run_elevator(self, elevator_number, destination_floor):
        self.elevators[elevator_number].go_to_floor(destination_floor)

    def fire_alarm(self):
        print("\nFIRE ALARM! All elevators moving to bottom floor.")
        for elevator in self.elevators:
            elevator.go_to_floor(self.bottom_floor)

if __name__ == "__main__":
    building = Building(1, 10, 3)

    building.run_elevator(0, 7)
    building.run_elevator(1, 5)

    building.fire_alarm()

#3rd Question
class Elevator:
    def __init__(self, bottom, top):
        self.bottom = bottom
        self.top = top
        self.current_floor = bottom

    def floor_up(self):
        if self.current_floor < self.top:
            self.current_floor += 1
            print(f"Elevator now at floor {self.current_floor}")

    def floor_down(self):
        if self.current_floor > self.bottom:
            self.current_floor -= 1
            print(f"Elevator now at floor {self.current_floor}")

    def go_to_floor(self, target_floor):
        while self.current_floor < target_floor:
            self.floor_up()

        while self.current_floor > target_floor:
            self.floor_down()
class Building:
    def __init__(self, bottom, top, elevator_count):
        self.bottom = bottom
        self.top = top
        self.elevators = []

        for i in range(elevator_count):
            elevator = Elevator(bottom, top)
            self.elevators.append(elevator)

    def run_elevator(self, elevator_number, destination_floor):
        print(f"\nRunning elevator {elevator_number} to floor {destination_floor}")
        self.elevators[elevator_number].go_to_floor(destination_floor)

    def fire_alarm(self):
        print("\n🔥 FIRE ALARM! All elevators going to bottom floor.")
        for elevator in self.elevators:
            elevator.go_to_floor(self.bottom)

building = Building(1, 10, 3)

building.run_elevator(0, 7)
building.run_elevator(1, 5)

# Trigger fire alarm
building.fire_alarm()

#4th Question
import random

class Car:
    def __init__(self, registration_number, max_speed):
        self.registration_number = registration_number
        self.max_speed = max_speed
        self.current_speed = 0
        self.distance_traveled = 0

    def accelerate(self, speed_change):
        self.current_speed += speed_change

        if self.current_speed > self.max_speed:
            self.current_speed = self.max_speed

        if self.current_speed < 0:
            self.current_speed = 0

    def drive(self, hours):
        self.distance_traveled += self.current_speed * hours

class Race:
    def __init__(self, name, distance_km, cars):
        self.name = name
        self.distance_km = distance_km
        self.cars = cars

    def hour_passes(self):
        for car in self.cars:
            speed_change = random.randint(-10, 15)
            car.accelerate(speed_change)
            car.drive(1)

    def print_status(self):
        print("\nCurrent race status:")
        print(f"{'Car':10} {'Speed(km/h)':15} {'Distance(km)':15}")

        for car in self.cars:
            print(f"{car.registration_number:10} {car.current_speed:15} {car.distance_traveled:15.1f}")

    def race_finished(self):
        for car in self.cars:
            if car.distance_traveled >= self.distance_km:
                return True
        return False

cars = []

for i in range(10):
    car = Car(f"ABC-{i+1}", random.randint(100, 200))
    cars.append(car)

race = Race("Grand Demolition Derby", 8000, cars)

hours = 0

while not race.race_finished():
    hours += 1
    race.hour_passes()

    if hours % 10 == 0:
        race.print_status()

print("\n Race finished!")
race.print_status()
