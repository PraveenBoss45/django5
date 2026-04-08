from django.db import models

class Useraccount(models.Model):

    ROLE_CHOICES = [
        ('employer','Employer'),
        ('jobseeker','Job Seeker'),
    ]

    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=50)
    email = models.EmailField(primary_key=True)
    phonenumber = models.BigIntegerField()
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.firstname


class StudentFeedback(models.Model):   # FIXED INDENTATION
    student_name = models.CharField(max_length=100)
    student_email = models.EmailField()   # FIXED
    course_name = models.CharField(max_length=100)
    faculty_name = models.CharField(max_length=100)
    rating = models.IntegerField()
    comments = models.TextField()
    submitted_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.student_name