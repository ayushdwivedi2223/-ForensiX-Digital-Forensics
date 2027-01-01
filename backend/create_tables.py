from app.database.base import Base
from app.database.connection import engine

# Import models
from app.models import User


def create_tables():

    Base.metadata.create_all(bind=engine)

    print("SUCCESS: Database Tables Created!")
    print("ForensiX User Model Registered.")


if __name__ == "__main__":
    create_tables()