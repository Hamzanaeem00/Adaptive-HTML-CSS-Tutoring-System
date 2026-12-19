
from datetime import datetime, timezone

from app.models.assessment import SkillMastery


def calculate_mastery(answers):
    """
    Calculate mastery using:
    - Main MCQ performance: 60%
    - Follow-up verification: 40%
    - Hint usage: reduces the MCQ credit slightly.

    Correct answer without hint = 100% MCQ credit.
    Correct answer with hint = 80% MCQ credit.
    Incorrect answer = 0% MCQ credit.
    """

    if not answers:
        return 0.0

    question_scores = []

    for answer in answers:
        mcq_credit = 0.0

        if answer.is_correct:
            mcq_credit = 1.0

            if answer.hint_used:
                mcq_credit = 0.80

        # A wrong main answer receives no follow-up credit.
        if not answer.is_correct:
            question_score = mcq_credit * 100

        # A correct main answer with a completed follow-up.
        elif answer.follow_up_response is not None:
            follow_up_credit = (
                1.0 if answer.follow_up_correct is True else 0.0
            )

            question_score = (
                0.60 * mcq_credit
                + 0.40 * follow_up_credit
            ) * 100

        # If no follow-up exists, use MCQ performance alone.
        else:
            question_score = mcq_credit * 100

        question_scores.append(question_score)

    return round(
        sum(question_scores) / len(question_scores), 2
    )


def get_mastery_level(score):
    if score >= 85:
        return "Advanced"
    elif score >= 70:
        return "Proficient"
    elif score >= 50:
        return "Developing"
    else:
        return "Beginner"


def update_skill_mastery(db, user_id, skill_id, answers):
    """
    Update cumulative mastery for a student's skill.

    Previous mastery is combined with the latest assessment
    using a question-count-weighted average.
    """

    if not answers:
        return {
            "attempt_mastery": 0.0,
            "overall_mastery": 0.0,
            "mastery_level": "Not Started",
        }

    score = calculate_mastery(answers)

    total_questions = len(answers)

    correct_count = sum(
        1 for answer in answers if answer.is_correct
    )

    mastery_record = db.query(SkillMastery).filter(
        SkillMastery.user_id == user_id,
        SkillMastery.skill_id == skill_id
    ).first()

    if mastery_record is None:
        mastery_record = SkillMastery(
            user_id=user_id,
            skill_id=skill_id,
            mastery_score=score,
            questions_attempted=total_questions,
            questions_correct=correct_count,
            mastery_level=get_mastery_level(score),
            last_updated=datetime.now(timezone.utc),
        )

        db.add(mastery_record)

    else:
        previous_count = mastery_record.questions_attempted
        new_count = previous_count + total_questions

        if new_count > 0:
            updated_score = (
                mastery_record.mastery_score * previous_count
                + score * total_questions
            ) / new_count

            mastery_record.mastery_score = round(
                updated_score, 2
            )

        mastery_record.questions_attempted = new_count

        mastery_record.questions_correct += correct_count

        mastery_record.mastery_level = get_mastery_level(
            mastery_record.mastery_score
        )

        mastery_record.last_updated = datetime.now(timezone.utc)

    db.commit()
    db.refresh(mastery_record)

    return {
        "attempt_mastery": score,
        "overall_mastery": round(
            mastery_record.mastery_score, 2
        ),
        "mastery_level": mastery_record.mastery_level,
    }
