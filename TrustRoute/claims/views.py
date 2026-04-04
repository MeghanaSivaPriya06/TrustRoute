from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from rest_framework.response import Response
from .models import Claim
from .serializers import ClaimSerializer
from policy.models import Policy

class CreateClaim(generics.CreateAPIView):
    queryset = Claim.objects.all()
    serializer_class = ClaimSerializer

    def perform_create(self, serializer):
        policy = serializer.validated_data['policy']
        amount = serializer.validated_data['amount_requested']

        auto_limit = policy.coverage_amount * 0.2

        # zero-touch claim logic
        if amount <= auto_limit:
            status = 'approved'
        else:
            status = 'pending'

        serializer.save(status=status)


class ListClaims(generics.ListAPIView):
    queryset = Claim.objects.all()
    serializer_class = ClaimSerializer

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Claim
from policy.models import Policy

@login_required
def submit_claim(request):
    active_policy = Policy.objects.filter(user=request.user, is_active=True).first()

    if not active_policy:
        return render(request, "claims/no_policy.html")

    if request.method == "POST":
        reason = request.POST.get("reason")

        claim = Claim.objects.create(
            user=request.user,
            policy=active_policy,
            reason=reason,
            status='submitted'
        )

        return redirect('my_claims')

    return render(request, 'claims/submit_claim.html', {
        "policy": active_policy
    })


@login_required
def my_claims(request):
    claims = Claim.objects.filter(user=request.user).order_by('-date_filed')
    return render(request, 'claims/my_claims.html', {
        "claims": claims
    })