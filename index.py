class smartPhone:
  def __init__(self, brand, model ,battery):
    self.brand = brand
    self.model = model
    self.battery = battery

  def call(self, number):
    print(f"{self.brand} {self.model} is calling {number}...")
  
  def charge(self, amount):
    self.battery = min(100, self.battery + amount)
    print(f"Battery charged to {self.battery}%")

class gamingPhone(smartPhone):
  def __init__(self, brand, model, battery, cooling_system):
    super().__init__(brand, model, battery)
    self.cooling_system = cooling_system

  def play_game(self, game_name):
    if self.battery > 10:
      print(f"playing{game_name} with {self.cooling_system} cooling!")
      self.battery -= 10

    else:
      print("Battery too loe to play games!")


phone1 = smartPhone(" Apple", "iPhone15", 80)
phone2 = gamingPhone("Asus", "ROG Phone 7", 90, "Liquid Cooling")

phone1.call("123-456")
phone1.charge(15)

phone2.call("789-123")
phone2.play_game("Genshin Impact")
phone2.charge(5)


# Polymorphism Challenge
class Vehicle:
  def move(self):
    print("Vehicle is moving...")

class Car(Vehicle):
  def move(self):
    print("Driving")

class Plane(Vehicle):
  def move(self):
    print("Flying")

class Boat(Vehicle):
  def move(self):
    print("Sailing")

vehicles = [Car(), Plane(), Boat()]
for v in vehicles:
  v.move()