
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.user import User
from app.routers.auth import get_current_user
from app.engine.recommendation_engine import (
    generate_recommendations
)

router = APIRouter(
    prefix="/recommendations",
    tags=["Recommendations"]
)


@router.get("/me")
def get_my_recommendations(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    recommendations = generate_recommendations(
        db=db,
        user_id=current_user.id
    )

    return {
        "student_name": current_user.name,
        "total_skills": len(recommendations),
        "recommendations": recommendations
    }
