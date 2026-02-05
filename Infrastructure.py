class Office():
    employeesNum = 0

    def __init__(self,name):
        self.name = name
        self.employees = []


    @classmethod
    def change_emps_num(cls, num):
        cls.employeesNum = num


    @staticmethod
    def calculate_lateness(targetHour, moveHour, distance, velocity):
        if velocity <= 0:
            return True
        travel_time = distance / velocity
        arrival_time = moveHour + travel_time
        return arrival_time > targetHour    

    def get_all_employees(self):
        return self.employees

    def get_employee(self,empId):
        for employee in self.employees:
            if employee.id == empId:
                return employee
        return None

    def hire(self,employee):
        self.employees.append(employee)
        Office.employeesNum += 1
        print(f"{employee.name} hired.")

    def fire(self,empId):
        for employee in self.employees:
            if employee.id == empId:
                self.employees.remove(employee)
                Office.fire -= 1
                print(f"Employee {empId} fired.")
        return None
    
    
    def deduct(self,empId,deduction):
        employee = self.get_employee(empId)
        if employee:
            employee.salary -= deduction

    
    def reward(self,empId,reward):
        employee = self.get_employee(empId)
        if employee:
            employee.salary += reward


    def check_lateness(self,empId,moveHour):
        employee = self.get_employee(empId)
        if employee:
            is_late = self.calculate_lateness(9,moveHour,employee.distanceToWork,employee.car.velocity)

            if is_late:
                self.deduct(empId,10)
                print(f"{employee.name} is late! Deducted 10 LE")
            else:
                self.reward(empId,10)
                print(f"{employee.name} is on time! Rewarded 10 LE")



class Car:
    def __init__(self,name,fuelRate,velocity):
        self.name = name
        self.fuelRate = fuelRate
        self.velocity = velocity
        

    @property
    def velocity(self):
        return self._velocity
        
    @velocity.setter
    def velocity(self, value):
        if 0 <= value <= 200:
            self._velocity = value
        else:
            self._velocity = 0

        
    @property
    def fuelRate(self):
        return self._fuelRate
        
    @fuelRate.setter
    def fuelRate(self, value):
        if 0 <= value <= 100:
            self._fuelRate = value
        else:
            self._fuelRate = 100 if value > 100 else 0        

        
        
    def run(self,velocity,distance):
        self.velocity = velocity
        
        posible_distance = min(distance,self.fuelRate)
        self.fuelRate -= posible_distance

        remaning_distance = distance - posible_distance
        self.stop(remaning_distance)


    def stop(self,remaning_distance):
        self.velocity = 0
        if remaning_distance == 0:
            print(f"You arrived at your destination Fuel left: {self.fuelRate}")
        else:
            print(f"Car Stopped! Your are {remaning_distance} km away. Out of fuel")
