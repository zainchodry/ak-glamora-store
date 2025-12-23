from django.urls import path
from . views import *
from django.contrib.auth import views as auth_views
from . forms import LoginForm

urlpatterns = [
    path('register/', register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html', authentication_form=LoginForm), name='login'),
    path('logout/', logout_view, name='logout'),
    path('profile/update/', profile_update_view, name='profile_update'),
    path('profile/', profile_view, name='profile'),
]