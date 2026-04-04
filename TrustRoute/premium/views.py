from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from users.models import User
from .utils import calculate_dynamic_premium

class DynamicPremium(APIView):
    def get(self, request, user_id):
        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return Response({"error": "User not found"}, status=404)

        premium = calculate_dynamic_premium(user.zone)

        return Response({
            "user": user.username,
            "zone": user.zone,
            "weekly_premium": premium
        })

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import RiskFactor
from policy.models import Policy
from .utils import calculate_dynamic_premium

@login_required
def premium_preview(request):
    policy = Policy.objects.filter(user=request.user, is_active=True).first()
    risk = RiskFactor.objects.get(user=request.user)

    final_price = calculate_dynamic_premium(policy.base_weekly_price, risk)

    policy.final_weekly_price = final_price
    policy.save()

    return render(request, 'premium/premium_preview.html', {
        "policy": policy,
        "risk": risk,
        "final_price": final_price
    })