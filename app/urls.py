from django.urls import path
from django.contrib.auth import views as auth_views
from .views import register, create_news

urlpatterns = [
    path('register/', register, name='register'),
    path('create/', create_news, name='create_news'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(template_name='logged_out.html'), name='logout'),
]