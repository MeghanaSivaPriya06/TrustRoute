from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class TriggerLog(models.Model):
    from django.conf import settings
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    trigger_name = models.CharField(max_length=100)
    message = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.trigger_name} - {self.user.username}"