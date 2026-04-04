from django.db import models
from django.contrib.auth.models import User
from policy.models import Policy
from django.utils import timezone
from django.conf import settings

class Claim(models.Model):
    STATUS_CHOICES = (
        ('submitted', 'Submitted'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('auto_approved', 'Auto Approved'),
    )


    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    policy = models.ForeignKey(Policy, on_delete=models.CASCADE)
    reason = models.TextField()
    date_filed = models.DateTimeField(default=timezone.now)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='submitted')

    auto_reason = models.TextField(blank=True, null=True)  # why auto-approved (weather alert, traffic spike, etc.)

    def __str__(self):
        return f"Claim - {self.user.username} - {self.status}"