class Robot:
    def __init__(self, name, task, battery_level = 100):
        self.name = name
        self.task = task
        self.battery_level = battery_level

    def perform_task(self):
        if self.battery_level <= 0:
            print(f"{self.name} has no battery left! Please recharge.")
        else:
            print(f"{self.name} is performing task: {self.task}")
            self.battery_level -= 10
            if self.battery_level < 0:
                self.battery_level = 0

    def recharge(self):
        self.battery_level = 100
        print(f"{self.name} is fully recharged.")

    def status(self):
        print(f"Name: {self.name}, Task: {self.task}, Battery Level: {self.battery_level}%")


robot = Robot("R2-D2", "cleaning")
robot.status()
robot.perform_task()
robot.status()
robot.recharge()
robot.status()
