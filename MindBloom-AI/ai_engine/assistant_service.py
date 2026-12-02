from ai_engine.ai_service import CognitiveAIService
from ai_engine.performance_analyzer import PerformanceAnalyzer


class PerformanceAssistant:

    @staticmethod
    def answer_question(user, question):

        question = question.strip().lower()

        if not question:
            return {
                "answer": "Please enter a question about your game performance.",
                "suggestions": []
            }

        detailed = PerformanceAnalyzer.analyze_user(user)

        analysis = CognitiveAIService.get_user_analysis(user)

        performance = analysis["performance"]
        recommendations = analysis["recommendations"]
        difficulties = analysis["difficulty_suggestions"]

        if detailed["total_games"] == 0:
            return {
                "answer": (
                    "You have not recorded any cognitive games yet. "
                    "Start playing a game so I can analyse your performance."
                ),
                "suggestions": [
                    "Try Memory Matching.",
                    "Start with the Easy difficulty.",
                    "Play a game to begin tracking your progress."
                ]
            }

        score = detailed["average_score"]
        accuracy = detailed["average_accuracy"]
        average_time = detailed["average_time"]
        total_games = detailed["total_games"]
        game_analysis = detailed["game_analysis"]

        suggestions = []

        if any(word in question for word in [
            "best game", "best performing", "which game"
        ]):

            if game_analysis:
                best_game = max(
                    game_analysis,
                    key=game_analysis.get
                )

                answer = (
                    f"Your best-performing game is {best_game}, "
                    f"with an average score of {game_analysis[best_game]}."
                )

                suggestions.append(
                    f"Continue practising {best_game}."
                )
            else:
                answer = "There is not enough game-wise data yet."

        elif any(word in question for word in [
            "score", "marks", "average"
        ]):

            answer = (
                f"Your average game score is {score} "
                f"across {total_games} recorded games."
            )

            if score < 50:
                suggestions.append("Try shorter practice sessions.")
            elif score < 80:
                suggestions.append(
                    "Continue practising to improve your scores."
                )
            else:
                suggestions.append(
                    "Consider gradually increasing game difficulty."
                )

        elif any(word in question for word in [
            "accuracy", "accurate", "mistakes"
        ]):

            answer = f"Your average game accuracy is {accuracy}%."

            if accuracy < 60:
                suggestions.append(
                    "Take your time when completing each activity."
                )
            elif accuracy < 85:
                suggestions.append(
                    "Focus on consistency during practice."
                )
            else:
                suggestions.append(
                    "Maintain your current practice routine."
                )

        elif any(word in question for word in [
            "time", "speed", "faster", "slow"
        ]):

            answer = (
                f"Your average game completion time is "
                f"{average_time} seconds."
            )

            suggestions.append(
                "Focus on accuracy before trying to improve speed."
            )

        elif any(word in question for word in [
            "recommend", "suggest", "practice", "improve", "should i"
        ]):

            answer = (
                "Here are recommendations based on your recorded "
                "game performance."
            )

            for item in recommendations[:4]:
                suggestions.append(
                    f"{item['game']}: {item['recommendation']} "
                    f"Suggested level: {item['suggested_difficulty']}."
                )

        elif any(word in question for word in [
            "difficulty", "level", "hard", "easy"
        ]):

            answer = "Here are your suggested game difficulty levels."

            for item in difficulties[:4]:
                suggestions.append(
                    f"{item['game']}: "
                    f"{item['suggested_difficulty']} level."
                )

        else:

            answer = (
                f"You have completed {total_games} games. "
                f"Your average score is {score} and your average "
                f"accuracy is {accuracy}%. "
                f"Your average completion time is {average_time} seconds."
            )

            suggestions = [
                "Which game am I performing best in?",
                "How can I improve my accuracy?",
                "What difficulty should I try?",
                "What should I practise next?"
            ]

        return {
            "answer": answer,
            "suggestions": suggestions
        }