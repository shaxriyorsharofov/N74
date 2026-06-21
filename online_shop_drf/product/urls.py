from django.urls import path
from .views import CreateProduct, DetailProduct

urlpatterns = [
    path('create', CreateProduct.as_view()),
    path('detail/<int:pk>', DetailProduct.as_view()),
]
