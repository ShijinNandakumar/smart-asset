from django.urls import path
from . import views

urlpatterns = [
    path('raise/', views.raise_ticket, name='raise_ticket'),
]
