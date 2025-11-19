from django.db import models
from django.utils import timezone


# Create your models here.

class ToDo(models.Model):
    CreatedAt=models.DateTimeField(default=timezone.now)
    Name=models.CharField(max_length=50)
    description=models.TextField(default="")
    status=models.BooleanField(default=False)  #default status=false means,initially the value is false and later after completion can be changed to true.
    
    def __str__(self):
        return self.Name

    
