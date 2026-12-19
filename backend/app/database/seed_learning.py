
from app.database.connection import SessionLocal
from app.database.init_db import initialize_database
from app.models.learning import Skill


SKILLS = [
    {
        "title": "HTML Fundamentals",
        "slug": "html-fundamentals",
        "description": "Learn HTML tags, elements, attributes and basic document structure.",
        "category": "HTML",
        "display_order": 1,
    },
    {
        "title": "HTML Text & Links",
        "slug": "html-text-links",
        "description": "Learn headings, paragraphs, hyperlinks and images.",
        "category": "HTML",
        "display_order": 2,
    },
    {
        "title": "HTML Lists & Forms",
        "slug": "html-lists-forms",
        "description": "Understand ordered lists, unordered lists, forms and input elements.",
        "category": "HTML",
        "display_order": 3,
    },
    {
        "title": "CSS Fundamentals",
        "slug": "css-fundamentals",
        "description": "Understand CSS syntax, selectors, classes and IDs.",
        "category": "CSS",
        "display_order": 4,
    },
    {
        "title": "CSS Styling & Box Model",
        "slug": "css-styling-box-model",
        "description": "Learn colors, typography, margins, padding and borders.",
        "category": "CSS",
        "display_order": 5,
    },
    {
        "title": "CSS Layout & Positioning",
        "slug": "css-layout-positioning",
        "description": "Explore display properties, Flexbox and CSS positioning.",
        "category": "CSS",
        "display_order": 6,
    },
]


def seed_skills():
    initialize_database()
    db = SessionLocal()

    try:
        added = 0

        for skill_data in SKILLS:
            existing_skill = (
                db.query(Skill)
                .filter(Skill.slug == skill_data["slug"])
                .first()
            )

            if existing_skill:
                print(f"Already exists: {skill_data['title']}")
                continue

            skill = Skill(**skill_data)
            db.add(skill)
            added += 1

        db.commit()

        print(f"\nSuccessfully added {added} new skills.")
        print(f"Total learning areas: {db.query(Skill).count()}")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    seed_skills()
