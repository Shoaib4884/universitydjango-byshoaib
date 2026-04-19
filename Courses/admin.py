from django.contrib import admin
from Courses.models import Data,Student
# Register your models here.


@admin.register(Data)
class Courses(admin.ModelAdmin):
    list_display =["id","Name","Type","Duration","Fee","Information"]
    
    
    
@admin.register(Student)
class Applied(admin.ModelAdmin):
    list_display =["id","Name","Type","Email","Course","Marks","City","Gender","Father"]
