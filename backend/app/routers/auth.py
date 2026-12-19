
from fastapi import APIRouter, Depends, HTTPException, Response, Request
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.user import User, StudentProfile
from app.schemas.auth import (
    RegisterRequest,
    LoginRequest,
    StudentResponse
)
from app.services.security import (
    hash_password,
    verify_password,
    create_access_token,
    decode_access_token
)

router = APIRouter(prefix="/auth", tags=["Authentication"])


def get_current_user(
    request: Request,
    db: Session = Depends(get_db)
):
    token = request.cookies.get("codetutor_session")

    if not token:
        raise HTTPException(status_code=401, detail="Not authenticated")

    payload = decode_access_token(token)

    if not payload:
        raise HTTPException(status_code=401, detail="Invalid session")

    user = db.query(User).filter(
        User.id == int(payload["sub"])
    ).first()

    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    return user


@router.post("/register")
def register(
    data: RegisterRequest,
    db: Session = Depends(get_db)
):
    email = str(data.email).lower().strip()
    name = data.name.strip()

    if len(name) < 2:
        raise HTTPException(status_code=422, detail="Please enter a valid name")

    existing_user = db.query(User).filter(
        User.email == email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="An account with this email already exists"
        )

    try:
        user = User(
            name=name,
            email=email,
            password_hash=hash_password(data.password),
            role="student"
        )

        db.add(user)
        db.flush()

        student_profile = StudentProfile(
            user_id=user.id,
            student_id=f"STU-{1000 + user.id}",
            learning_status="Beginner"
        )

        db.add(student_profile)
        db.commit()

        return {
            "message": "Account created successfully",
            "student_id": student_profile.student_id
        }

    except Exception:
        db.rollback()
        raise


@router.post("/login")
def login(
    data: LoginRequest,
    response: Response,
    db: Session = Depends(get_db)
):
    email = str(data.email).lower().strip()

    user = db.query(User).filter(
        User.email == email
    ).first()

    if not user or not verify_password(
        data.password,
        user.password_hash
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    token = create_access_token(user.id, user.role)

    response.set_cookie(
        key="codetutor_session",
        value=token,
        httponly=True,
        secure=False,
        samesite="lax",
        max_age=60 * 60 * 24
    )

    return {"message": "Login successful"}


@router.get("/me", response_model=StudentResponse)
def get_me(
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    profile = db.query(StudentProfile).filter(
        StudentProfile.user_id == user.id
    ).first()

    return {
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "role": user.role,
        "student_id": profile.student_id if profile else None,
        "learning_status": profile.learning_status if profile else None
    }


@router.post("/logout")
def logout(response: Response):
    response.delete_cookie(
        key="codetutor_session",
        httponly=True,
        secure=False,
        samesite="lax"
    )

    return {"message": "Logged out successfully"}
