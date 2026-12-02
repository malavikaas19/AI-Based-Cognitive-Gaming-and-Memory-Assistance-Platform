
import json

from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_protect

from progress_tracking.models import GamePerformance


@login_required
def cognitive_games(request):
    return render(
        request,
        "integration/cognitive_games.html"
    )


@login_required
@require_POST
@csrf_protect
def save_game_result(request):

    try:
        data = json.loads(request.body)

        game_mapping = {
            "memory": "Memory Matching",
            "number": "Number Sequence",
            "picture": "Picture Recognition",
            "color": "Color Recognition",
        }

        game_key = data.get("game")
        game_name = game_mapping.get(game_key)

        if not game_name:
            return JsonResponse(
                {"error": "Invalid game name."},
                status=400
            )

        score = float(data.get("score", 0))
        accuracy = float(data.get("accuracy", 0))
        completion_time = float(data.get("completion_time", 0))
        attempts = int(data.get("attempts", 1))

        if not (
            0 <= score <= 100
            and 0 <= accuracy <= 100
            and completion_time > 0
            and attempts >= 1
        ):
            return JsonResponse(
                {"error": "Invalid performance values."},
                status=400
            )

        difficulty = data.get("difficulty", "Easy")

        if difficulty not in ["Easy", "Medium", "Hard"]:
            return JsonResponse(
                {"error": "Invalid difficulty."},
                status=400
            )

        record = GamePerformance.objects.create(
            user=request.user,
            game_name=game_name,
            score=score,
            accuracy=accuracy,
            completion_time=completion_time,
            attempts=attempts,
            difficulty=difficulty
        )

        return JsonResponse({
            "message": "Game result saved successfully.",
            "record_id": record.id
        })

    except (ValueError, TypeError, json.JSONDecodeError):
        return JsonResponse(
            {"error": "Invalid request data."},
            status=400
        )
