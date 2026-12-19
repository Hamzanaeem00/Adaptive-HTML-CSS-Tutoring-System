from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.learning import Skill, Lesson
from app.models.user import User
from app.routers.auth import get_current_user
from app.engine.progression_engine import get_skill_progression


router = APIRouter(
    prefix="/learning",
    tags=["Learning"]
)


def check_skill_access(db, user_id: int, skill_id: int):

    progression = get_skill_progression(db, user_id)

    for item in progression:
        if item["skill_id"] == skill_id:
            if not item["is_unlocked"]:
                raise HTTPException(
                    status_code=403,
                    detail=(
                        "This learning area is locked. "
                        "Pass the previous level with at least "
                        "75%, using zero hints."
                    )
                )

            return

    raise HTTPException(
        status_code=404,
        detail="Learning area not found."
    )


# --------------------------------------------------
# 1. Get all skills with unlocking information
# --------------------------------------------------

@router.get("/skills")
def get_skills(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    skills = (
        db.query(Skill)
        .order_by(Skill.display_order)
        .all()
    )

    progression = get_skill_progression(
        db,
        current_user.id
    )

    progression_map = {
        item["skill_id"]: item
        for item in progression
    }

    result = []

    for skill in skills:

        status = progression_map.get(skill.id, {})

        result.append({
            "id": skill.id,
            "title": skill.title,
            "slug": skill.slug,
            "description": skill.description,
            "category": skill.category,
            "display_order": skill.display_order,

            "lesson_count": len([
                lesson for lesson in skill.lessons
                if lesson.is_published
            ]),

            "is_unlocked": status.get("is_unlocked", False),
            "is_completed": status.get("is_completed", False),

            "unlock_requirement": (
                None
                if status.get("is_unlocked")
                else "Pass the previous level with at least 75% and zero hints."
            ),
        })

    return result


# --------------------------------------------------
# 2. Get one skill
# --------------------------------------------------

@router.get("/skills/{skill_id}")
def get_skill(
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

    check_skill_access(
        db,
        current_user.id,
        skill_id
    )

    return {
        "id": skill.id,
        "title": skill.title,
        "slug": skill.slug,
        "description": skill.description,
        "category": skill.category,
        "display_order": skill.display_order,
    }


# --------------------------------------------------
# 3. Get lessons for a skill
# --------------------------------------------------

@router.get("/skills/{skill_id}/lessons")
def get_lessons(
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

    check_skill_access(
        db,
        current_user.id,
        skill_id
    )

    lessons = (
        db.query(Lesson)
        .filter(
            Lesson.skill_id == skill_id,
            Lesson.is_published == True
        )
        .order_by(Lesson.display_order)
        .all()
    )

    return [
        {
            "id": lesson.id,
            "skill_id": lesson.skill_id,
            "title": lesson.title,
            "content": lesson.content,
            "display_order": lesson.display_order,
        }
        for lesson in lessons
    ]


# --------------------------------------------------
# 4. Get one lesson
# --------------------------------------------------

@router.get("/lessons/{lesson_id}")
def get_lesson(
    lesson_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    lesson = (
        db.query(Lesson)
        .filter(
            Lesson.id == lesson_id,
            Lesson.is_published == True
        )
        .first()
    )

    if not lesson:
        raise HTTPException(
            status_code=404,
            detail="Lesson not found."
        )

    check_skill_access(
        db,
        current_user.id,
        lesson.skill_id
    )

    return {
        "id": lesson.id,
        "skill_id": lesson.skill_id,
        "title": lesson.title,
        "content": lesson.content,
        "display_order": lesson.display_order,
    }