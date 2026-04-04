from django.urls import path
from .views import CreateClaim, ListClaims
from . import views

urlpatterns = [
    path('create/', CreateClaim.as_view()),
    path('list/', ListClaims.as_view()),
    path('new/', views.submit_claim, name='submit_claim'),
    path('mine/', views.my_claims, name='my_claims'),
]