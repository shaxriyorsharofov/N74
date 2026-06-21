from django.urls import path
from .views import *


urlpatterns = [
    path('update/<int:pk>',ProductUpdateView.as_view())  
]