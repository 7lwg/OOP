from HR import Employee
from Infrastructure import Office, Car

def run_project():
    fiat_128 = Car(name="Fiat 128", fuelRate=100, velocity=0)

    samy = Employee(
        name="Samy", 
        money=1000, 
        mood="Happy", 
        healthRate=90, 
        id=101, 
        car=fiat_128, 
        email="samy@it-office.com", 
        salary=5000, 
        distanceToWork=20
    )

    company = Office(name="ITI Smart Village")

    company.hire(samy)
    print(f"Total employees in all offices: {Office.employeesNum}")

    print("\n--- Daily Routine Starts ---")

    samy.eat(3)  
    samy.sleep(7) 


    print(f"\n{samy.name} is commuting...")
    samy.drive(distance=20, velocity=60)


    company.check_lateness(empId=101, moveHour=8.5)


    samy.work(8) 
    samy.buy(2)  
    
    company.reward(empId=101, reward=500) 
    print(f"Samy's new salary after reward: {samy.salary}")

    
    print("\n--- Car Maintenance ---")
    samy.refuel(50) 



if __name__ == "__main__":
    run_project()