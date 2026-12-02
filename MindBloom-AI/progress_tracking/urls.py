from django.urls import path
from . import views

app_name = 'progress_tracking'

urlpatterns = [
    path(
        'ai-dashboard/',
        views.ai_dashboard,
        name='ai_dashboard'
    ),

    path(
        'dashboard/',
        views.ai_dashboard,
        name='dashboard'
    ),
]