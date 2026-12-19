
from app.models.learning import Skill, Lesson
from app.models.assessment import (
    SkillMastery,
    StudentAnswer,
    AssessmentAttempt,
)


def get_recent_performance(db, user_id, skill_id, limit=10):
    """
    Retrieve the student's most recent answers for a skill.
    """

    recent_answers = (
        db.query(StudentAnswer)
        .join(
            AssessmentAttempt,
            StudentAnswer.attempt_id == AssessmentAttempt.id
        )
        .filter(
            AssessmentAttempt.user_id == user_id,
            AssessmentAttempt.skill_id == skill_id,
            AssessmentAttempt.status == "completed",
        )
        .order_by(StudentAnswer.answered_at.desc())
        .limit(limit)
        .all()
    )

    if not recent_answers:
        return None

    total = len(recent_answers)

    correct = sum(
        1 for answer in recent_answers
        if answer.is_correct
    )

    hinted = sum(
        1 for answer in recent_answers
        if answer.hint_used
    )

    return {
        "recent_questions": total,
        "recent_accuracy": round(correct / total * 100, 2),
        "hint_usage_rate": round(hinted / total * 100, 2),
    }


def generate_recommendations(db, user_id):
    """
    Generate personalized, rule-based recommendations
    using cumulative mastery and recent performance.
    """

    skills = db.query(Skill).order_by(
        Skill.display_order
    ).all()

    recommendations = []

    for skill in skills:

        mastery = db.query(SkillMastery).filter(
            SkillMastery.user_id == user_id,
            SkillMastery.skill_id == skill.id
        ).first()

        lessons = db.query(Lesson).filter(
            Lesson.skill_id == skill.id,
            Lesson.is_published.is_(True)
        ).order_by(
            Lesson.display_order
        ).all()

        lesson_list = [
            {
                "id": lesson.id,
                "title": lesson.title
            }
            for lesson in lessons
        ]

        recent = get_recent_performance(
            db, user_id, skill.id
        )

        if mastery is None:
            score = None
            level = "Not assessed"

            action = "start_learning"

            message = (
                f"Start learning {skill.title} "
                "and complete its first assessment."
            )

        else:
            score = mastery.mastery_score
            level = mastery.mastery_level

            if score < 50:
                action = "revise_lessons"

                message = (
                    f"Your mastery of {skill.title} needs improvement. "
                    "Review the lessons before attempting another assessment."
                )

            elif score < 70:
                action = "practise_more"

                message = (
                    f"Practise {skill.title} again to strengthen "
                    "your understanding."
                )

            elif score < 85:
                action = "continue_practising"

                message = (
                    f"You're making progress in {skill.title}. "
                    "Complete more practice to strengthen your mastery."
                )

            else:
                action = "move_forward"

                message = (
                    f"Great work on {skill.title}! "
                    "You're ready to explore the next learning area."
                )

            # Recent performance can reveal a new learning difficulty.
            if recent and recent["recent_questions"] >= 5:

                if recent["recent_accuracy"] < 40:
                    action = "revise_lessons"

                    message = (
                        f"Your recent answers suggest difficulty with "
                        f"{skill.title}. Review the lessons and try again."
                    )

                elif recent["recent_accuracy"] < 60:
                    action = "practise_more"

                    message = (
                        f"Your recent performance in {skill.title} "
                        "suggests that more practice would help."
                    )

            # High hint usage is a signal for additional support.
            if recent and recent["hint_usage_rate"] >= 60:
                message += (
                    " You also used hints frequently, so try practising "
                    "the concepts independently."
                )

        recommendations.append({
            "skill_id": skill.id,
            "skill_title": skill.title,
            "category": skill.category,
            "mastery_score": score,
            "mastery_level": level,
            "action": action,
            "message": message,
            "lessons": lesson_list,
            "recent_performance": recent,
        })

    priority = {
        "revise_lessons": 1,
        "practise_more": 2,
        "start_learning": 3,
        "continue_practising": 4,
        "move_forward": 5,
    }

    recommendations.sort(
        key=lambda item: (
            priority[item["action"]],
            item["mastery_score"]
            if item["mastery_score"] is not None
            else 0
        )
    )

    return recommendations
