
from django.contrib.auth.models import User
from ai_engine.performance_analyzer import PerformanceAnalyzer

user = User.objects.first()

if user:
    result = PerformanceAnalyzer.analyze_user(user)

    print("\n--- AI PERFORMANCE ANALYSIS ---")

    for key, value in result.items():
        print(f"{key}: {value}")

else:
    print("Create a user and add game results first.")
