from django.urls import path
from .views import CreatePolicy, ListPolicies
from . import views

urlpatterns = [
    path('create/', CreatePolicy.as_view()),
    path('list/', ListPolicies.as_view()),
    path('my/', views.my_policies, name='my_policies'),
    path('buy/', views.buy_policy, name='buy_policy'),
]