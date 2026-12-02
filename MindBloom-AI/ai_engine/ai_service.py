
from ai_engine.performance_analyzer import PerformanceAnalyzer
from ai_engine.recommendation_engine import RecommendationEngine
from ai_engine.difficulty_adjuster import DifficultyAdjuster

from progress_tracking.models import GamePerformance


class CognitiveAIService:

    @staticmethod
    def get_user_analysis(user):

        performance = PerformanceAnalyzer.analyze_user(user)

        recommendations = (
            RecommendationEngine.generate_recommendations(user)
        )

        # Get unique game names without default ordering
        game_names = (
            GamePerformance.objects
            .filter(user=user)
            .order_by()
            .values_list('game_name', flat=True)
            .distinct()
        )

        difficulty_results = []

        for game_name in game_names:

            difficulty = DifficultyAdjuster.suggest_difficulty(
                user,
                game_name
            )

            difficulty_results.append(difficulty)

        return {
            "performance": performance,
            "recommendations": recommendations,
            "difficulty_suggestions": difficulty_results
        }

