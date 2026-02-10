from django.urls import path
from . import views

urlpatterns = [
    path('assign/', views.assign_asset, name='assign_asset'),
]
