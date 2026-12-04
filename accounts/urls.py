from django.urls import path
from .views import welcome, RegisterView

urlpatterns = [
    path('welcome/', welcome, name='welcome'),
    path('register/', RegisterView.as_view(), name='register'),
]