from django.db import models
# Create your models here.


class Student(models.Model):
    name=models.CharField()
    age=models.IntegerField()
    grade=models.IntegerField()
    city=models.CharField()

    def __str__(self):
        return self.name
    
class Patient(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=10)
    disease = models.CharField(max_length=100)
    doctor = models.CharField(max_length=100)
    admitted_date = models.DateField()
    bill_amount = models.IntegerField()
    room_no = models.IntegerField()
    status = models.CharField(max_length=50)

    def __str__(self):
        return self.name
    
class Student_info(models.Model):
    name=models.CharField()
    department=models.CharField()
    marks=models.IntegerField()
    attendence = models.IntegerField()
    year=models.IntegerField()
    city=models.CharField()
    mentor=models.CharField()
    fees_paid=models.IntegerField()

    def __str__(self):
        return  self.name

 

from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    price = models.FloatField()
    published_date = models.DateField()
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.title
 
 




  