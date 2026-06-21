from django.urls import path
from .views import *


urlpatterns = [
    path('create-list', ProductCreateListView.as_view()) ,
    path('detail/<int:id>', ProductUpdateDeleteDetailView.as_view()) ,
]
