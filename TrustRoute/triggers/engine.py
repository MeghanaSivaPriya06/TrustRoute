import random
from premium.models import RiskFactor
from claims.models import Claim
from triggers.models import TriggerLog
from policy.models import Policy

# -------------- TRIGGER 1: WEATHER ALERT ----------------
def trigger_weather_alert(user):
    risk = RiskFactor.objects.get(user=user)

    # Simulate API: 0 = normal, 1 = rain, 2 = storm
    alert = random.choice([0, 1, 2])

    if alert == 0:
        risk.weather_risk = 1.0
        message = "Weather normal."
    elif alert == 1:
        risk.weather_risk = 1.2
        message = "Moderate rain — slight premium increase."
    else:
        risk.weather_risk = 1.5
        message = "Severe storm — premium significantly increased."

    risk.save()
    TriggerLog.objects.create(user=user, trigger_name="Weather Alert", message=message)

    return message


# -------------- TRIGGER 2: TRAFFIC SPIKE ----------------
def trigger_traffic_congestion(user):
    risk = RiskFactor.objects.get(user=user)
    congestion = random.choice([1, 2, 3]) # 1=normal, 3=heavy

    risk.traffic_risk = 1 + (congestion * 0.1)
    risk.save()

    message = f"Traffic Level {congestion} — Risk updated."
    TriggerLog.objects.create(user=user, trigger_name="Traffic Alert", message=message)
    return message


# -------------- TRIGGER 3: ACCIDENT ZONE ---------------
def trigger_accident_hotspot(user):
    risk = RiskFactor.objects.get(user=user)

    accident_nearby = random.choice([True, False])

    if accident_nearby:
        risk.accident_zone_risk = 1.4
        message = "Accident hotspot detected!"
    else:
        risk.accident_zone_risk = 1.0
        message = "No accidents nearby."

    risk.save()
    TriggerLog.objects.create(user=user, trigger_name="Accident Zone Alert", message=message)
    return message


# -------------- TRIGGER 4: WATER LOGGING --------------
def trigger_water_logging(user):
    risk = RiskFactor.objects.get(user=user)

    safe_zone = random.choice([True, False])

    if safe_zone:
        risk.water_logging_risk = 0.8
        risk.safe_zone_discount = 2
        message = "Safe zone detected — discount applied."
    else:
        risk.water_logging_risk = 1.2
        risk.safe_zone_discount = 0
        message = "Water logging risk — no discount."

    risk.save()
    TriggerLog.objects.create(user=user, trigger_name="Water Logging Alert", message=message)
    return message


# -------------- TRIGGER 5: AUTO CLAIM ------------------
def trigger_auto_claim(user):
    severe_weather = random.choice([True, False])
    severe_traffic = random.choice([True, False])

    if severe_weather or severe_traffic:
        policy = Policy.objects.filter(user=user, is_active=True).first()

        claim = Claim.objects.create(
            user=user,
            policy=policy,
            reason="Auto-triggered due to severe conditions.",
            status="auto_approved",
            auto_reason="Severe weather/traffic detected."
        )

        TriggerLog.objects.create(
            user=user,
            trigger_name="Auto Claim Approval",
            message="Claim approved automatically due to conditions."
        )

        return "Auto-claim approved!"

    return "Conditions normal — no auto claim."