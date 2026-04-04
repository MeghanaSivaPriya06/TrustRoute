from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from .models import Policy
from .serializers import PolicySerializer

class CreatePolicy(generics.CreateAPIView):
    queryset = Policy.objects.all()
    serializer_class = PolicySerializer

class ListPolicies(generics.ListAPIView):
    queryset = Policy.objects.all()
    serializer_class = PolicySerializer

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Policy

@login_required
def my_policies(request):
    policies = Policy.objects.filter(user=request.user)
    return render(request, 'policy/my_policies.html', {"policies": policies})

@login_required
def buy_policy(request):
    if request.method == 'POST':
        policy_type = request.POST.get("policy_type")
        new_policy = Policy.objects.create(
            user=request.user,
            policy_type=policy_type,
            base_weekly_price=50 if policy_type == "standard" else 80,
            final_weekly_price=50 if policy_type == "standard" else 80,
        )
        new_policy.activate_for_one_week()
        return redirect('my_policies')

    return render(request, 'policy/buy_policy.html')