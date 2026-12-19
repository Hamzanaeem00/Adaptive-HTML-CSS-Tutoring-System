
from sqlalchemy import inspect, text
from app.database.connection import engine


def migrate_questions():
    inspector = inspect(engine)

    existing_columns = {
        column["name"]
        for column in inspector.get_columns("questions")
    }

    with engine.begin() as connection:

        if "hint" not in existing_columns:
            connection.execute(
                text("ALTER TABLE questions ADD COLUMN hint TEXT")
            )
            print("Added hint column.")

        if "follow_up_options" not in existing_columns:
            connection.execute(
                text(
                    "ALTER TABLE questions "
                    "ADD COLUMN follow_up_options JSON"
                )
            )
            print("Added follow_up_options column.")

    print("Question table migration completed.")


if __name__ == "__main__":
    migrate_questions()
