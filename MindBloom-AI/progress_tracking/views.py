from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from ai_engine.ai_service import CognitiveAIService


@login_required
def ai_dashboard(request):
    analysis = CognitiveAIService.get_user_analysis(request.user)

    context = {
        "performance": analysis["performance"],
        "recommendations": analysis["recommendations"],
        "difficulty_suggestions": analysis["difficulty_suggestions"],
    }

    return render(
        request,
        "progress_tracking/ai_dashboard.html",
        context
    )
