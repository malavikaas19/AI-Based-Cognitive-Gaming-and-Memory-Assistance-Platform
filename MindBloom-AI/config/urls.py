
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views

from . import views


urlpatterns = [

    # Admin
    path('admin/', admin.site.urls),

    # MindBloom AI Homepage
    path('', views.home, name='home'),

    # Authentication
    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='registration/login.html',
            redirect_authenticated_user=True
        ),
        name='login'
    ),

    path('register/', views.register, name='register'),

    path(
        'logout/',
        auth_views.LogoutView.as_view(next_page='/login/'),
        name='logout'
    ),

    # Profile
    path(
        'profile/edit/',
        views.edit_profile,
        name='edit_profile'
    ),

    # AI Dashboard
    path('', include('progress_tracking.urls')),

    # Cognitive Games
    path('integration/', include('integration.urls')),

    # Daily Reminders
    path('reminders/', include('reminders.urls')),

    # Caregiver
    path('caregiver/', include('caregiver.urls')),

    # AI Performance Assistant
    path('ai/', include('ai_engine.urls')),

]
