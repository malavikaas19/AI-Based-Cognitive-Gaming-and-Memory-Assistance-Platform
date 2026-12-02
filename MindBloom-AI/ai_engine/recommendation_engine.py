
from progress_tracking.models import GamePerformance


class RecommendationEngine:

    @staticmethod
    def generate_recommendations(user):

        games = GamePerformance.objects.filter(user=user)

        if not games.exists():
            return [
                {
                    "game": "Getting Started",
                    "recommendation": (
                        "Play your first cognitive game "
                        "to begin tracking your progress."
                    ),
                    "suggested_difficulty": "Easy"
                }
            ]

        # Remove default ordering before using distinct()
        game_names = (
            games.order_by()
            .values_list('game_name', flat=True)
            .distinct()
        )

        recommendations = []

        for game_name in game_names:

            records = games.filter(
                game_name=game_name
            ).order_by('-played_at')

            latest = records.first()
            recent_records = list(records[:5])

            avg_accuracy = sum(
                record.accuracy for record in recent_records
            ) / len(recent_records)

            avg_score = sum(
                record.score for record in recent_records
            ) / len(recent_records)

            current_difficulty = latest.difficulty

            if avg_accuracy >= 85 and avg_score >= 80:

                recommendation = (
                    "You have performed consistently well. "
                    "Consider trying the next difficulty level."
                )

                if current_difficulty == "Easy":
                    suggested_difficulty = "Medium"
                elif current_difficulty == "Medium":
                    suggested_difficulty = "Hard"
                else:
                    suggested_difficulty = "Hard"

            elif avg_accuracy >= 60:

                recommendation = (
                    "Continue practising this game "
                    "to build consistency."
                )

                suggested_difficulty = current_difficulty

            else:

                recommendation = (
                    "Consider additional practice with "
                    "shorter and simpler sessions."
                )

                if current_difficulty == "Hard":
                    suggested_difficulty = "Medium"
                elif current_difficulty == "Medium":
                    suggested_difficulty = "Easy"
                else:
                    suggested_difficulty = "Easy"

            recommendations.append({
                "game": game_name,
                "average_score": round(avg_score, 2),
                "average_accuracy": round(avg_accuracy, 2),
                "recommendation": recommendation,
                "suggested_difficulty": suggested_difficulty
            })

        return recommendations
