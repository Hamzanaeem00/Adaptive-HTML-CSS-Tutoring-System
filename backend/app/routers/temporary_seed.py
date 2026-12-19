
import os
import secrets

from fastapi import APIRouter, Header, HTTPException

from app.database.seed_learning import seed_skills
from app.database.seed_lessons import seed_lessons
from app.database.seed_questions import seed_questions

router = APIRouter(
    prefix="/temporary-setup",
    tags=["Temporary Setup"]
)


@router.post("/seed-content")
def seed_production_content(
    x_seed_secret: str = Header(default="")
):
    expected_secret = os.getenv("SEED_SECRET")

    if not expected_secret:
        raise HTTPException(
            status_code=503,
            detail="Setup is not configured"
        )

    if not secrets.compare_digest(x_seed_secret, expected_secret):
        raise HTTPException(
            status_code=403,
            detail="Invalid setup secret"
        )

    try:
        seed_skills()
        seed_lessons()
        seed_questions()

        return {
            "message": "Learning content seeded successfully",
            "skills": 6,
            "lessons": 12,
            "questions": 60
        }

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Seeding failed: {str(exc)}"
        )
