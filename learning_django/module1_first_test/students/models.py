from django.db import models

# Create your models here.
class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    sex = models.CharField(max_length=50, blank=True)
    age = models.IntegerField()
    graduation_year = models.IntegerField()

    def __str__(self):
        return self.first_name

    # def __str__(self):
    #     return self.first_name + ' ' + self.last_name