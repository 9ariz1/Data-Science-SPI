# wap to create clss employee with three vriables empid, empname and salary mow initilaized variables by constructor and display its
# value test this class with data of three employees

class Employee():
    def __init__(self,empid,empname,salary):
        self.empid=empid
        self.empname=empname
        self.salary=salary
    def display(self):
        print("Employee ID : ",self.empid)
        print("Employee Name: ",self.empname)
        print("Employee Salary : ",self.salary)

e=Employee(1,"Rohit",80000)
e.display()
e=Employee(2,"Abhay",70000)
e.display()
e=Employee(3,"Nitin",90000)
e.display()