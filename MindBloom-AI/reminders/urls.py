
from django.urls import path
from . import views

app_name = 'reminders'

urlpatterns = [
    path('', views.reminder_dashboard, name='reminder_dashboard'),
    path('add/', views.add_reminder, name='add_reminder'),
    path('complete/<int:reminder_id>/', views.complete_reminder, name='complete_reminder'),
    path('delete/<int:reminder_id>/', views.delete_reminder, name='delete_reminder'),
]
