from django.urls import path, include
from .views import CreateAccountView, ActivationView, ChangePasswordAPIView, ForgotPasswordAPIView, RecoveryPasswordAPIView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path('register/', CreateAccountView.as_view(), name='register'),
    path('act/<str:identifier>/<str:activation_code>/', ActivationView.as_view(), name='activation'),
    path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('changepassword/', ChangePasswordAPIView.as_view(), name='changepassword'),
    path('forgotpassword/', ForgotPasswordAPIView.as_view(), name='Забыли пароль'),
    path('recoverypassword/', RecoveryPasswordAPIView.as_view(), name='Восстановление пароля'),
]
