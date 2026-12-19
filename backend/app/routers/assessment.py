from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from datetime import datetime, timezone

from app.database.connection import get_db
from app.models import (
    Skill,
    Question,
    AssessmentAttempt,
    StudentAnswer,
)
from app.models.user import User
from app.routers.auth import get_current_user
from app.engine.adaptive_engine import update_skill_mastery
from app.engine.progression_engine import (
    is_skill_unlocked,
    get_skill_progression,
)


router = APIRouter(
    prefix="/assessment",
    tags=["Assessment"]
)


class FollowUpSubmission(BaseModel):
    question_id: int
    selected_answer: str


# --------------------------------------------------
# 1. Start an assessment
# --------------------------------------------------

@router.post("/skills/{skill_id}/start")
def start_assessment(
    skill_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    skill = db.query(Skill).filter(
        Skill.id == skill_id
    ).first()

    if not skill:
        raise HTTPException(
            status_code=404,
            detail="Learning area not found."
        )

    if not is_skill_unlocked(
        db,
        current_user.id,
        skill_id
    ):
        raise HTTPException(
            status_code=403,
            detail="This skill is locked. Complete the previous level first."
        )

    questions = (
        db.query(Question)
        .filter(
            Question.skill_id == skill_id,
            Question.is_active == True
        )
        .order_by(Question.display_order)
        .all()
    )

    if not questions:
        raise HTTPException(
            status_code=404,
            detail="No active questions found for this skill."
        )

    attempt = AssessmentAttempt(
        user_id=current_user.id,
        skill_id=skill_id,
        total_questions=len(questions),
        correct_answers=0,
        status="in_progress",
    )

    db.add(attempt)
    db.commit()
    db.refresh(attempt)

    return {
        "message": "Assessment started successfully.",
        "attempt_id": attempt.id,
        "skill": skill.title,
        "total_questions": len(questions),
        "questions": [
            {
                "id": question.id,
                "question_text": question.question_text,
                "options": question.options,
                "difficulty": question.difficulty,
                "question_number": index + 1,
            }
            for index, question in enumerate(questions)
        ]
    }


# --------------------------------------------------
# 2. Submit main MCQ answer
# --------------------------------------------------

@router.post("/attempts/{attempt_id}/answer")
def submit_answer(
    attempt_id: int,
    question_id: int,
    selected_answer: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    attempt = db.query(AssessmentAttempt).filter(
        AssessmentAttempt.id == attempt_id,
        AssessmentAttempt.user_id == current_user.id,
        AssessmentAttempt.status == "in_progress",
    ).first()

    if not attempt:
        raise HTTPException(
            status_code=404,
            detail="Active assessment not found."
        )

    question = db.query(Question).filter(
        Question.id == question_id,
        Question.skill_id == attempt.skill_id,
        Question.is_active == True,
    ).first()

    if not question:
        raise HTTPException(
            status_code=404,
            detail="Question not found in this assessment."
        )

    if selected_answer not in question.options:
        raise HTTPException(
            status_code=400,
            detail="Invalid answer option."
        )

    existing_answer = db.query(StudentAnswer).filter(
        StudentAnswer.attempt_id == attempt_id,
        StudentAnswer.question_id == question_id,
    ).first()

    if existing_answer and existing_answer.selected_answer is not None:
        raise HTTPException(
            status_code=409,
            detail="You have already answered this question."
        )

    is_correct = selected_answer == question.correct_answer

    # If a hint was requested, an unanswered StudentAnswer
    # record already exists. Update it rather than creating
    # another record.
    if existing_answer:

        existing_answer.selected_answer = selected_answer
        existing_answer.is_correct = is_correct

        # Preserve the hint usage recorded by the backend.

        student_answer = existing_answer

    else:

        student_answer = StudentAnswer(
            attempt_id=attempt_id,
            question_id=question_id,
            selected_answer=selected_answer,
            is_correct=is_correct,
            hint_used=False,
        )

        db.add(student_answer)

    if is_correct:
        attempt.correct_answers += 1

    db.commit()
    db.refresh(student_answer)

    return {
        "is_correct": is_correct,
        "explanation": question.explanation,

        "follow_up_question": (
            question.follow_up_question
            if is_correct else None
        ),

        "follow_up_options": (
            question.follow_up_options
            if is_correct else None
        ),

        "message": (
            "Correct! Now let's check your understanding."
            if is_correct
            else "Not quite. Review the explanation and try to understand the concept."
        )
    }


# --------------------------------------------------
# 3. Submit follow-up MCQ
# --------------------------------------------------

@router.post("/attempts/{attempt_id}/follow-up")
def submit_follow_up(
    attempt_id: int,
    data: FollowUpSubmission,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    attempt = db.query(AssessmentAttempt).filter(
        AssessmentAttempt.id == attempt_id,
        AssessmentAttempt.user_id == current_user.id,
        AssessmentAttempt.status == "in_progress",
    ).first()

    if not attempt:
        raise HTTPException(
            status_code=404,
            detail="Active assessment not found."
        )

    answer = db.query(StudentAnswer).filter(
        StudentAnswer.attempt_id == attempt_id,
        StudentAnswer.question_id == data.question_id,
    ).first()

    if not answer or answer.selected_answer is None:
        raise HTTPException(
            status_code=404,
            detail="MCQ answer not found."
        )

    if not answer.is_correct:
        raise HTTPException(
            status_code=400,
            detail="Follow-up verification is only available after a correct MCQ answer."
        )

    if answer.follow_up_response is not None:
        raise HTTPException(
            status_code=409,
            detail="Understanding check already submitted."
        )

    question = db.query(Question).filter(
        Question.id == data.question_id,
        Question.skill_id == attempt.skill_id,
        Question.is_active == True,
    ).first()

    if not question or not question.follow_up_options:
        raise HTTPException(
            status_code=404,
            detail="Follow-up MCQ is not available."
        )

    if data.selected_answer not in question.follow_up_options:
        raise HTTPException(
            status_code=400,
            detail="Invalid follow-up option."
        )

    is_correct = (
        data.selected_answer == question.follow_up_answer
    )

    answer.follow_up_response = data.selected_answer
    answer.follow_up_correct = is_correct

    db.commit()

    return {
        "is_correct": is_correct,
        "message": (
            "Excellent! You demonstrated your understanding."
            if is_correct
            else "Not quite. Review the concept and keep practising."
        )
    }


# --------------------------------------------------
# 4. Complete an assessment
# --------------------------------------------------

@router.post("/attempts/{attempt_id}/complete")
def complete_assessment(
    attempt_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    attempt = db.query(AssessmentAttempt).filter(
        AssessmentAttempt.id == attempt_id,
        AssessmentAttempt.user_id == current_user.id,
        AssessmentAttempt.status == "in_progress",
    ).first()

    if not attempt:
        raise HTTPException(
            status_code=404,
            detail="Active assessment not found."
        )

    answers = db.query(StudentAnswer).filter(
        StudentAnswer.attempt_id == attempt_id
    ).all()

    if len(answers) != attempt.total_questions:
        raise HTTPException(
            status_code=400,
            detail="Please answer all questions before completing the assessment."
        )

    if any(answer.selected_answer is None for answer in answers):
        raise HTTPException(
            status_code=400,
            detail="Please answer all questions before completing the assessment."
        )

    unanswered_follow_ups = [
        answer for answer in answers
        if answer.is_correct
        and answer.follow_up_response is None
    ]

    if unanswered_follow_ups:
        raise HTTPException(
            status_code=400,
            detail="Please complete all understanding checks before finishing."
        )

    correct_count = sum(
        1 for answer in answers
        if answer.is_correct
    )

    verified_count = sum(
        1 for answer in answers
        if answer.follow_up_correct is True
    )

    hints_used = sum(
        1 for answer in answers
        if answer.hint_used
    )

    score_percentage = round(
        (correct_count / attempt.total_questions) * 100,
        2
    )

    passed = (
        score_percentage >= 75
        and hints_used == 0
    )

    attempt.correct_answers = correct_count
    attempt.status = "completed"
    attempt.completed_at = datetime.now(timezone.utc)

    mastery_result = update_skill_mastery(
        db=db,
        user_id=current_user.id,
        skill_id=attempt.skill_id,
        answers=answers,
    )

    db.commit()

    # Refresh progression after completing this assessment.
    progression = get_skill_progression(
        db,
        current_user.id
    )

    current_status = next(
        (
            item for item in progression
            if item["skill_id"] == attempt.skill_id
        ),
        None
    )

    next_skill = None

    if current_status and current_status["is_completed"]:

        skills = (
            db.query(Skill)
            .order_by(Skill.display_order)
            .all()
        )

        for index, skill in enumerate(skills):

            if skill.id == attempt.skill_id and index + 1 < len(skills):
                following_skill = skills[index + 1]

                next_skill = {
                    "id": following_skill.id,
                    "title": following_skill.title,
                }

                break

    return {
        "message": "Assessment completed successfully.",
        "attempt_id": attempt.id,
        "total_questions": attempt.total_questions,
        "correct_answers": correct_count,
        "incorrect_answers": (
            attempt.total_questions - correct_count
        ),
        "score_percentage": score_percentage,
        "follow_up_questions_verified": verified_count,
        "hints_used": hints_used,
        "passed": passed,
        "next_skill": next_skill,
        "status": attempt.status,
        "mastery": mastery_result,
    }


# --------------------------------------------------
# 5. Get a hint and record hint usage
# --------------------------------------------------

@router.get(
    "/attempts/{attempt_id}/questions/{question_id}/hint"
)
def get_question_hint(
    attempt_id: int,
    question_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    attempt = db.query(AssessmentAttempt).filter(
        AssessmentAttempt.id == attempt_id,
        AssessmentAttempt.user_id == current_user.id,
        AssessmentAttempt.status == "in_progress",
    ).first()

    if not attempt:
        raise HTTPException(
            status_code=404,
            detail="Active assessment not found."
        )

    question = db.query(Question).filter(
        Question.id == question_id,
        Question.skill_id == attempt.skill_id,
        Question.is_active == True,
    ).first()

    if not question:
        raise HTTPException(
            status_code=404,
            detail="Question not found."
        )

    existing_answer = db.query(StudentAnswer).filter(
        StudentAnswer.attempt_id == attempt_id,
        StudentAnswer.question_id == question_id,
    ).first()

    if existing_answer and existing_answer.selected_answer is not None:
        raise HTTPException(
            status_code=400,
            detail="This question has already been answered."
        )

    # Record hint usage on the backend.
    # Create an unanswered record if one doesn't exist.
    if not existing_answer:

        hint_record = StudentAnswer(
            attempt_id=attempt_id,
            question_id=question_id,
            selected_answer=None,
            is_correct=None,
            hint_used=True,
        )

        db.add(hint_record)
        db.commit()

    return {
        "hint": question.hint or "Think carefully about the concept.",
        "hint_recorded": True,
    }