
from progress_tracking.models import GamePerformance


class PerformanceAnalyzer:

    @staticmethod
    def analyze_user(user):

        games = GamePerformance.objects.filter(user=user)

        if not games.exists():

            return {
                "status": "No Data",
                "message": "Play some cognitive games to generate your performance analysis.",
                "total_games": 0,
                "average_score": 0,
                "average_accuracy": 0,
                "average_time": 0,
                "game_analysis": {},
                "insights": []
            }

        total_games = games.count()

        average_score = sum(
            game.score for game in games
        ) / total_games

        average_accuracy = sum(
            game.accuracy for game in games
        ) / total_games

        average_time = sum(
            game.completion_time for game in games
        ) / total_games

        insights = []

        if average_score >= 80:
            insights.append("Your average game score is high.")

        elif average_score >= 50:
            insights.append(
                "You are making progress. Regular practice may help."
            )

        else:
            insights.append(
                "Consider practising with shorter and simpler activities."
            )

        if average_accuracy >= 80:
            insights.append(
                "Your recent game accuracy is strong."
            )

        elif average_accuracy >= 50:
            insights.append(
                "Continue practising to improve game accuracy."
            )

        else:
            insights.append(
                "Try taking your time when completing game activities."
            )

        if average_time > 0:
            insights.append(
                f"Your average game completion time is {average_time:.2f} seconds."
            )

        game_names = games.values_list(
            'game_name',
            flat=True
        ).distinct()

        game_analysis = {}

        for name in game_names:

            game_records = games.filter(game_name=name)

            avg_score = sum(
                record.score for record in game_records
            ) / game_records.count()

            game_analysis[name] = round(avg_score, 2)

        return {
            "status": "Success",
            "total_games": total_games,
            "average_score": round(average_score, 2),
            "average_accuracy": round(average_accuracy, 2),
            "average_time": round(average_time, 2),
            "game_analysis": game_analysis,
            "insights": insights
        }
