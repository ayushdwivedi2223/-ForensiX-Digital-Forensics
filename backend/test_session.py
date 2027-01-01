from sqlalchemy import text

from app.database.session import SessionLocal


def test_session():

    db = SessionLocal()

    try:
        result = db.execute(text("SELECT 1"))

        value = result.scalar_one()

        if value == 1:
            print("SUCCESS: Database Session Working!")
            print("ForensiX ORM Architecture Ready.")

    except Exception as e:
        print("Database Session Failed!")
        print(e)

    finally:
        db.close()
        print("Database Session Closed.")


if __name__ == "__main__":
    test_session()