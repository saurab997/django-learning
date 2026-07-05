from django.db import models

GENDER_CHOICES = [
    ("M",'Male'),
    ("F",'Female'),
    ("O",'Other'),
]

# Create your models here.

class School(models.Model):
    name = models.CharField()

    def __str__(self):
        return self.name
    
class Student(models.Model):
    name = models.CharField(max_length=30)
    roll = models.IntegerField()
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    course = models.CharField(max_length=30)
    dob = models.DateField()
    address = models.CharField(max_length=40)
    is_present = models.BooleanField()
    gender = models.CharField(choices=GENDER_CHOICES, null=True)
    instituition = models.ForeignKey(School, on_delete=models.CASCADE , null = True) #cascade implements dominos effect and ondelete = cascade deletes the main row if a foreign key element is deleted
 
    def __str__(self):
        return self.name + " " + self.phone #shows name and phone instead of object name in the student table view
    
    @property
    def age(self):
        from datetime import date
        dob = self.dob 
        today = date.today()
        age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
        return age 