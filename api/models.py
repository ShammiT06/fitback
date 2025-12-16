from django.db import models

class User_info(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)  
    phone_number = models.CharField(max_length=15, unique=True)

    def __str__(self):
        return self.name


class User_details(models.Model):
    user_name = models.OneToOneField(User_info,on_delete=models.CASCADE,related_name='details')
    age = models.IntegerField()
    weight = models.FloatField()
    height = models.FloatField()
    gender = models.CharField(max_length=10)

    def __str__(self):
        return f"{self.user_name.name}'s details"
