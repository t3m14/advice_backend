from .views import RegisterView
from rest_framework.documentation import path
urlpatterns = [
    
    path('register/', RegisterView.as_view(), name='register'),
]