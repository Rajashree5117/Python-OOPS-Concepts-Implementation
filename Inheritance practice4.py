'''define an employee class with attributes role,department,salary,this could showDetails() method
Create an Engineer class that inherits properties from Employee and students attributes:name and age'''


class Employee:
    def __init__(self,role,dept,salary):
        self.role=role
        self.dept=dept
        self.salary=salary
    def showDetails(self):
        print("role=",self.role)
        print("dept=",self.dept)
        print("salary=",self.salary)
class Engineer(Employee):
    def __init__(self, name,age):
        self.name=name
        self.age=age
        super().__init__("Engineer","IT","75000")
     
e1=Employee("DataAnalyst","power bi" , "60000")
e1.showDetails()
eng=Engineer("ShantanuNaidu Ratan Tata",40)
eng.showDetails()

        