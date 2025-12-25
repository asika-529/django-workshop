from django.db import models

class Course(models.Model):
    image = models.ImageField(upload_to='images')
    title = models.CharField(max_length=200)
    desc = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

class Student(models.Model):
    name = models.CharField(max_length=100)
    contact = models.IntegerField()
    email = models.EmailField(unique=True)
    message = models.TextField()
    isdelete=models.BooleanField(default=False)


    def __str__(self):
        return self.title