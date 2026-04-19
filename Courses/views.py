from django.shortcuts import render
from Courses.models import Data,Student
from django.contrib import messages



def show(req):
    bs = Data.objects.filter(Type = "BS")
    ms = Data.objects.filter(Type = "MS")
    phd =  Data.objects.filter(Type = "PHD")
    return render(req,"courses.html",context={"BS":bs,"MS":ms,"PHD":phd})



def course(req,type,name):
    course = Data.objects.get(Type = str(type),Name = str(name))
    return render(req,"single.html",context={"course":course})



    
def apply(req,type,name):
    if req.method == "POST":
        names = req.POST['name']
        father = req.POST['fathername']
        email = req.POST['email']
        city = req.POST['city']
        marks = req.POST['marks']
        gender = req.POST['gender']
        query = Student.objects.create(Name = names,Father = father,Email = email,City = city,Marks = marks,Gender = gender,
                                       Type = type,Course = name)
        messages.success(req, "Data saved successfully!")
        
    return render(req,"form.html",context={"name":name})

