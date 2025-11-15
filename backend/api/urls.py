from django.urls import path
from . import views

urlpatterns = [
    path('professionals', views.ProfessionalsView.as_view(), name='professionals'),
    path('professionals/bulk', views.ProfessionalsBulkView.as_view(), name='professionals_bulk'),
]

