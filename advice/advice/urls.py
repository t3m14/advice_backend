from django.urls import path, include
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from django_rest_passwordreset.views import (
    ResetPasswordRequestToken,
    ResetPasswordConfirm,
)
from rest_framework.documentation import include_docs_urls
from rest_framework.schemas import get_schema_view

urlpatterns = [
    # JWT аутентификация
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # Сброс пароля
    path('api/password_reset/', ResetPasswordRequestToken.as_view(), name='password_reset'),
    path('api/password_reset/confirm/', ResetPasswordConfirm.as_view(), name='password_reset_confirm'),

    
    # Документация API
    path('docs/', include_docs_urls(title='Your API')),
    path('schema/', get_schema_view(
        title="Advice API",
        description="API for all things",
        version="1.0.0"
    ), name='openapi-schema'),
    # users urls
    path('api/users/', include('users.urls')),
]