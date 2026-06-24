from django.urls import path
from . import views
from user_credentials.views import CustomLoginView
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('login/', CustomLoginView.as_view(), name= 'login'),
    path('register/', views.register, name= 'register'),
]