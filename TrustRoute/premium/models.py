from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class RiskFactor(models.Model):
    from django.conf import settings
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    weather_risk = models.FloatField(default=1.0)         # 1 = normal, >1 = dangerous
    traffic_risk = models.FloatField(default=1.0)
    accident_zone_risk = models.FloatField(default=1.0)
    water_logging_risk = models.FloatField(default=1.0)
    safe_zone_discount = models.FloatField(default=0.0)   # -2 means ₹2 discount/week

    updated_at = models.DateTimeField(auto_now=True)

    def total_multiplier(self):
        return (
            self.weather_risk +
            self.traffic_risk +
            self.accident_zone_risk +
            self.water_logging_risk
        ) / 4   # average risk

    def __str__(self):
        return f"Risk Factors for {self.user.username}"