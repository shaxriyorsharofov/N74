from django.urls import path
from .views import SignUpView, LoginView, PrifileView, TokenRefreshView

urlpatterns = [
    path('signup/', SignUpView.as_view()),
    path('login/', LoginView.as_view()),
    path('profile/', PrifileView.as_view()),
    path('token-refresh/', TokenRefreshView.as_view()),
]
