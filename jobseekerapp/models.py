from django.db import models

class JobSeekerProfile(models.Model):
    name = models.CharField(max_length=100)
    qualification = models.CharField(max_length=100)
    hobbies = models.TextField()
    skills = models.TextField()
    address = models.TextField()
    profile_photo = models.FileField(upload_to='profile_photos/', blank=True, null=True)

    def __str__(self):
        return self.name
