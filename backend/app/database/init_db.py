
from app.database.connection import Base, engine

from app.models import (
    User,
    StudentProfile,
    Skill,
    Lesson,
    Question,
    AssessmentAttempt,
    StudentAnswer,
    SkillMastery,
)


def initialize_database():
    Base.metadata.create_all(bind=engine)
