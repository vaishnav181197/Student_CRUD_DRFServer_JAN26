from django.db import models

# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=100)
    age=models.PositiveIntegerField()
    phone=models.CharField(max_length=12)
    batch=models.CharField(max_length=100)
    picture=models.ImageField(upload_to="Student_pictures")
    
    
# CORS:Cross-Origin Resource Sharing (CORS) is a browser security mechanism that allows a web server
# to declare which external domains are permitted to load its resources
# django-cors-headers - package to implement cors headers in django based servers