from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate,login
from Courses.models import Student



@login_required(login_url="/login")
def apply(req):
    return render(req,"admin.html")



def logins(req):
    if req.method == "POST":
        name = req.POST['name']
        password = req.POST['password']
        check = authenticate(username = name,password = password)
        if check is not None:
            login(req,check)
            return redirect("/Students")
         
    return render(req,"login.html")


def view(req,type):
    data = Student.objects.filter(Type = type)
    return render(req,"end.html",context={"type":type,"Data":data})


