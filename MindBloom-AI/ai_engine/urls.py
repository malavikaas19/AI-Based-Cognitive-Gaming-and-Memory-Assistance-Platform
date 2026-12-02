
from django.urls import path
from ai_engine import views

app_name = "ai_engine"

urlpatterns = [
    path(
        "assistant/",
        views.performance_assistant,
        name="performance_assistant"
    ),
]
