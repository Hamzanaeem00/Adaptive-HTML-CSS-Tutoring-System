from app.models.learning import Skill
from app.models.assessment import AssessmentAttempt, StudentAnswer


PASSING_SCORE = 75


def get_skill_progression(db, user_id: int):
    """
    Calculate which skills a student has passed and unlocked.

    A skill is passed when the student has at least one completed
    assessment with:
    - A score of at least 75%.
    - Zero hints used.
    - All required follow-up questions submitted.
    """

    skills = (
        db.query(Skill)
        .order_by(Skill.display_order)
        .all()
    )

    attempts = (
        db.query(AssessmentAttempt)
        .filter(
            AssessmentAttempt.user_id == user_id,
            AssessmentAttempt.status == "completed",
        )
        .all()
    )

    passed_skill_ids = set()

    for attempt in attempts:

        if not attempt.total_questions:
            continue

        score = (
            attempt.correct_answers / attempt.total_questions
        ) * 100

        if score < PASSING_SCORE:
            continue

        answers = (
            db.query(StudentAnswer)
            .filter(
                StudentAnswer.attempt_id == attempt.id
            )
            .all()
        )

        if len(answers) != attempt.total_questions:
            continue

        # Every question must have been answered.
        if any(answer.selected_answer is None for answer in answers):
            continue

        # No hints may have been used.
        if any(answer.hint_used for answer in answers):
            continue

        # Every correct main answer must have a submitted
        # follow-up understanding check.
        missing_follow_ups = any(
            answer.is_correct is True
            and answer.follow_up_response is None
            for answer in answers
        )

        if missing_follow_ups:
            continue

        passed_skill_ids.add(attempt.skill_id)

    progression = []

    for index, skill in enumerate(skills):

        if index == 0:
            is_unlocked = True
        else:
            previous_skill = skills[index - 1]
            is_unlocked = previous_skill.id in passed_skill_ids

        progression.append({
            "skill_id": skill.id,
            "is_unlocked": is_unlocked,
            "is_completed": skill.id in passed_skill_ids,
        })

    return progression


def is_skill_unlocked(db, user_id: int, skill_id: int) -> bool:

    progression = get_skill_progression(db, user_id)

    for item in progression:
        if item["skill_id"] == skill_id:
            return item["is_unlocked"]

    return False