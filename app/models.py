from django.db import models

# Create your models here.
class Students(models.Model):
    name = models.CharField(max_length = 200)
   # lname = models.CharField(max_length = 200)
    email = models.EmailField(max_length=200)
    course = models.CharField(max_length =200)
    #address = models.CharField(max_length = 100, verbose_name = "address")
    #age = models.IntegerField()
    #level = models.CharField(max_length = 20, verbose_name = "class")
    #dob = models.DateField()


    def __str__(self):
        return self.name
