
from django.urls import path
from . import views

app_name = "integration"

urlpatterns = [
    path(
        "save-game-result/",
        views.save_game_result,
        name="save_game_result"
    ),
    path(
        "games/",
        views.cognitive_games,
        name="cognitive_games"
    ),
]
