from django.urls import path
from . import views

urlpatterns = [
    path('professionals', views.create_professional, name='create_professional'),
]

