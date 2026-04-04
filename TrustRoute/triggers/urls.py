from django.urls import path
from . import views

urlpatterns = [
    path('run/', views.run_triggers, name='run_triggers'),
]