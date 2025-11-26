class Employee:
    name = "harry"
    salary = 452006

    def getInfo(self):
        print(f"name of the employee is {self.name} and his salary is {self.salary}")

sobj = Employee()

sobj.getInfo()