from app.database.connection import test_database_connection

try:
    if test_database_connection():
        print("SUCCESS: PostgreSQL Connected!")
        print("ForensiX Database is Ready.")
except Exception as e:
    print("DATABASE CONNECTION FAILED!")
    print(e)