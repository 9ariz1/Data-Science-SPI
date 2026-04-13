from django.shortcuts import render , redirect
from . models import Employee
# Create your views here.

def index(request):
    emp=Employee.objects.all()          # select * from employee 
    return render(request, 'index.html',{"emp":emp})

def add_employee(requset):
    if requset.method=="POST":
        empid=requset.POST['empid']
        empname=requset.POST['empname']
        department=requset.POST['department']
        salary=requset.POST['salary']
        # ORM (Object Relationship Mapping)
        emp=Employee(empid=empid,empname=empname,department=department,salary=salary)
        emp.save()
        return redirect('index')
    return render(requset, 'add_employee.html')

def deleteemp(request,empid):
    emp=Employee.objects.get(empid=empid)        # select * from Employee where empid=empid;
    emp.delete()
    return redirect('index')