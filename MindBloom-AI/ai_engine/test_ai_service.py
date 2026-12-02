
from django.test import TestCase
from django.contrib.auth.models import User

from progress_tracking.models import GamePerformance
from ai_engine.ai_service import CognitiveAIService


class CognitiveAITest(TestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username="ai_test_user",
            password="testpassword123"
        )

        GamePerformance.objects.create(
            user=self.user,
            game_name="Memory Match",
            score=90,
            accuracy=95,
            completion_time=40,
            attempts=1,
            difficulty="Easy"
        )

        GamePerformance.objects.create(
            user=self.user,
            game_name="Memory Match",
            score=85,
            accuracy=90,
            completion_time=50,
            attempts=1,
            difficulty="Easy"
        )

    def test_ai_service_returns_performance(self):

        result = CognitiveAIService.get_user_analysis(
            self.user
        )

        self.assertEqual(
            result["performance"]["total_games"], 2
        )

        self.assertEqual(
            result["performance"]["average_score"], 87.5
        )

    def test_ai_service_returns_recommendations(self):

        result = CognitiveAIService.get_user_analysis(
            self.user
        )

        self.assertEqual(
            len(result["recommendations"]), 1
        )

        self.assertEqual(
            result["recommendations"][0]["game"],
            "Memory Match"
        )

    def test_ai_service_returns_difficulty(self):

        result = CognitiveAIService.get_user_analysis(
            self.user
        )

        self.assertEqual(
            len(result["difficulty_suggestions"]), 1
        )

        self.assertEqual(
            result["difficulty_suggestions"][0]["suggested_difficulty"],
            "Medium"
        )
