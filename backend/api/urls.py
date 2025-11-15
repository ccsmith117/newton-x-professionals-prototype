from django.urls import path
from . import views

urlpatterns = [
    path('professionals', views.ProfessionalsView.as_view(), name='professionals'),
]

