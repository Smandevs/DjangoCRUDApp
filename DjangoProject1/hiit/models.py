from django.db import models

# Create your models here.

#creating a table/db entity
class Students(models.Model):
    name = models.CharField(max_length=250)
    email = models.CharField(max_length=50)
    phone = models.CharField(max_length=11)
    gender = models.CharField(max_length=6)
    country = models.CharField(default="Nigeria", max_length=225)

    def __str__(self):
        return f"{self.name} {self.email} {self.phone} {self.gender} {self.country}"

class Staff(models.Model):
    name = models.CharField(max_length=250)
    email = models.CharField(max_length=50)
    phone = models.CharField(max_length=11)
    home_address = models.CharField(default="null",max_length=300)
    staffId = models.CharField(max_length=11)
    designation = models.CharField( max_length=225)

    def __str__(self):
        return f"{self.name} {self.email} {self.phone} {self.home_address} {self.staffId} {self.designation}"