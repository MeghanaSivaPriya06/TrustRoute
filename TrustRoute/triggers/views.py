from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .engine import (
    trigger_weather_alert,
    trigger_traffic_congestion,
    trigger_accident_hotspot,
    trigger_water_logging,
    trigger_auto_claim
)
from .models import TriggerLog

@login_required
def run_triggers(request):
    user = request.user

    messages = {
        "weather": trigger_weather_alert(user),
        "traffic": trigger_traffic_congestion(user),
        "accident": trigger_accident_hotspot(user),
        "water": trigger_water_logging(user),
        "claim": trigger_auto_claim(user)
    }

    logs = TriggerLog.objects.filter(user=user).order_by('-timestamp')

    return render(request, "triggers/trigger_panel.html", {
        "messages": messages,
        "logs": logs
    })