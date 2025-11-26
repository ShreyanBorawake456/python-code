class Programmer: 
    company = "microsoft"

    def __init__(self,name,salary,pin):
        self.name = name
        self.salary = salary
        self.pin = pin

pobj = Programmer("shreyy",452006,12345)
print(pobj.company,pobj.name,pobj.salary)