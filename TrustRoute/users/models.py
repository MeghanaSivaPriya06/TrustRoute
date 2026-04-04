from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    phone = models.CharField(max_length=15, unique=True)
    address = models.TextField(null=True, blank=True)
    zone = models.CharField(max_length=50, default="normal")


from django.db import models
from django.contrib.auth.models import User


class WorkerProfile(models.Model):
    from django.conf import settings
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15)
    vehicle_type = models.CharField(max_length=50)
    delivery_zone = models.CharField(max_length=100)  # needed for dynamic premium model
    is_verified = models.BooleanField(default=False)

    def __str__(self):
        return self.user.username