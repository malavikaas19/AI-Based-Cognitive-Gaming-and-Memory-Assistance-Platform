
from django.urls import path
from . import views

app_name = 'caregiver'

urlpatterns = [
    path(
        '',
        views.caregiver_dashboard,
        name='caregiver_dashboard'
    ),
    path(
        'send-request/',
        views.send_connection_request,
        name='send_connection_request'
    ),
    path(
        'respond/<int:connection_id>/',
        views.respond_to_request,
        name='respond_to_request'
    ),
    path(
        'progress/<int:connection_id>/',
        views.connected_user_progress,
        name='connected_user_progress'
    ),
]
