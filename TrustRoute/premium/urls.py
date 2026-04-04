from django.urls import path
from .views import DynamicPremium
from . import views
urlpatterns = [
    path('calculate/<int:user_id>/', DynamicPremium.as_view()),
    path('preview/', views.premium_preview, name='premium_preview'),
]