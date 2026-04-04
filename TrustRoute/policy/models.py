from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta

class Policy(models.Model):
    POLICY_TYPES = (
        ('standard', 'Standard Coverage'),
        ('premium', 'Premium Coverage'),
    )

    from django.conf import settings
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    policy_type = models.CharField(max_length=20, choices=POLICY_TYPES, default='standard')
    start_date = models.DateTimeField(default=timezone.now)
    end_date = models.DateTimeField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    base_weekly_price = models.FloatField(default=50.0)  # base amount before dynamic premium
    final_weekly_price = models.FloatField(default=50.0)  # updated after risk model

    def activate_for_one_week(self):
        self.start_date = timezone.now()
        self.end_date = timezone.now() + timedelta(days=7)
        self.is_active = True
        self.save()

    def deactivate(self):
        self.is_active = False
        self.save()

    def __str__(self):
        return f"{self.user.username} - {self.policy_type}"