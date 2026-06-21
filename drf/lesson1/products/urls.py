from django.urls import path
from .views import *


urlpatterns = [
    path('create-list', ProductCreateListView.as_view()) ,
    path('create-list/<int:id>',ProductCreateListView.as_view())  
]
