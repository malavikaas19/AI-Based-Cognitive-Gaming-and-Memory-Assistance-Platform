
from progress_tracking.models import GamePerformance


class DifficultyAdjuster:

    DIFFICULTY_LEVELS = ["Easy", "Medium", "Hard"]

    @staticmethod
    def suggest_difficulty(user, game_name):

        records = GamePerformance.objects.filter(
            user=user,
            game_name=game_name
        ).order_by("-played_at")[:5]

        if not records.exists():

            return {
                "game": game_name,
                "current_difficulty": None,
                "suggested_difficulty": "Easy",
                "message": "Start with the easy level and record your performance."
            }

        records = list(records)

        latest = records[0]

        current_difficulty = latest.difficulty

        average_accuracy = sum(
            record.accuracy for record in records
        ) / len(records)

        average_score = sum(
            record.score for record in records
        ) / len(records)

        current_index = DifficultyAdjuster.DIFFICULTY_LEVELS.index(
            current_difficulty
        )

        # Consistently strong performance
        if average_accuracy >= 85 and average_score >= 80:

            suggested_index = min(
                current_index + 1,
                len(DifficultyAdjuster.DIFFICULTY_LEVELS) - 1
            )

            message = (
                "Your recent performance is strong. "
                "Consider trying a higher difficulty."
            )

        # Moderate performance
        elif average_accuracy >= 60:

            suggested_index = current_index

            message = (
                "Continue practising at your current difficulty."
            )

        # Lower performance
        else:

            suggested_index = max(
                current_index - 1,
                0
            )

            message = (
                "Consider practising at a simpler difficulty "
                "and progressing gradually."
            )

        suggested_difficulty = (
            DifficultyAdjuster.DIFFICULTY_LEVELS[suggested_index]
        )

        return {

            "game": game_name,

            "current_difficulty": current_difficulty,

            "suggested_difficulty": suggested_difficulty,

            "average_accuracy": round(average_accuracy, 2),

            "average_score": round(average_score, 2),

            "message": message

        }
