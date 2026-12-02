from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from ai_engine.assistant_service import PerformanceAssistant
from ai_engine.performance_analyzer import PerformanceAnalyzer


@login_required
def performance_assistant(request):

    answer = None
    suggestions = []
    question = ""

    # Get the user's cognitive game performance
    performance = PerformanceAnalyzer.analyze_user(request.user)

    if request.method == "POST":

        question = request.POST.get("question", "").strip()

        if question:
            result = PerformanceAssistant.answer_question(
                request.user,
                question
            )

            answer = result["answer"]
            suggestions = result["suggestions"]

    context = {
        "answer": answer,
        "suggestions": suggestions,
        "question": question,
        "performance": performance,
    }

    return render(
        request,
        "ai_engine/performance_assistant.html",
        context
    )