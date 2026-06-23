from django.db import models

# Create your models here.
class stud(models.Model):
    username=models.CharField(max_length=255)
    password=models.CharField(max_length=100)

class studdata(models.Model):
    username=models.CharField(max_length=255)
    password=models.CharField(max_length=100)
    studentname=models.CharField(max_length=200)
    department=models.CharField(max_length=200)
    rollno=models.IntegerField()
    doj=models.DateField()
    email=models.EmailField(default="test@example.com")
    sportsachievement=models.CharField(max_length=255)
    academicachievement=models.CharField(max_length=255)
    presentdays=models.IntegerField(default=0)

class result(models.Model):
    studentname=models.CharField(max_length=255)
    roll=models.IntegerField()
    webtechnology=models.IntegerField()
    datastructure=models.IntegerField()
    datascience=models.IntegerField()
    cloudcomputing=models.IntegerField()
    mobilecomputing=models.IntegerField()
    total=models.IntegerField()



class Photo(models.Model):
 productname=models.CharField(max_length=255)
 image = models.ImageField(upload_to='photos/')
 uploaded_at = models.DateTimeField(auto_now_add=True)

