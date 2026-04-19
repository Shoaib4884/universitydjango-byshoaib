from django.db import models

# Create your models here.
class Data(models.Model):
    Name = models.CharField(max_length=255)
    Type = models.CharField(max_length=255)
    Duration =  models.CharField(max_length=255)
    Fee =  models.CharField(max_length=255)
    Information = models.TextField()
    
    

class Student(models.Model):
    Name = models.CharField(max_length=255)
    Father = models.CharField(max_length=255)
    Email =  models.CharField(max_length=255)
    Course =  models.CharField(max_length=255)
    Type =  models.CharField(max_length=255)
    Gender =  models.CharField(max_length=255)
    City =  models.CharField(max_length=255)
    Marks =  models.CharField(max_length=255)