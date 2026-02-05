class Person:
    def __init__(self,name,money,mood,healthRate):
        self.name = name
        self.money = money
        self.mood = mood
        self.healthRate = healthRate

    
    def sleep(self,hours):
        if hours == 7:
            self.mood = "happy"
        elif hours < 7:
            self.mood = "tired"
        else:
            self.mood = "lazy"
        print(f"{self.name} slept for {hours} hours. Mood is now: {self.mood}")

    def eat(self,meals):
        if meals == 3:
            self.healthRate = 100
        elif meals == 2:
            self.healthRate = 75
        elif meals == 1:
            self.healthRate = 50
        print(f"{self.name} ate {meals} meals. Health rate is now: {self.healthRate}")

    def buy(self,items):
        self.money -= items*10
        print(f"{self.name} bought {items} items. Remaining money: {self.money} L.E")


class Employee(Person):
    def __init__(self,name,money,mood,healthRate,id,car,email,salary,distanceToWork):
        super().__init__(name,money,mood,healthRate)
        self.id = id
        self.car = car
        self.email = email
        self.salary = salary
        self.distanceToWork = distanceToWork


    def work(self,hours):
        if hours == 8:
            self.mood = "happy"
        elif hours > 8:
            self.mood = "tired"
        else:
            self.mood = "Lazy"
        print(f"{self.name} is working for {hours} hours. Mood is now: {self.mood}")

    def drive(self,distance,velocity):
        self.car.run(velocity,distance)

    def refuel(self,gasAmount=100):
        self.car.fuelRate += gasAmount
        print(f"Refueling the car with {gasAmount} liters. Current fuel: {self.car.fuelRate}")

    def send_mail(self,to,subject):
        print(f"sending email to {to}: {subject}")
        

