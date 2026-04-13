from django.shortcuts import render , redirect
from . models import Student
# Create your views here.

def index(request):
    stu=Student.objects.all()
    return render(request,'index.html',{'stu':stu})

def deletestu(request,rollno):
    stu=Student.objects.get(rollno=rollno)
    stu.delete()
    return redirect('index')