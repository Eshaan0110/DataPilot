from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.core.database import engine

with engine.connect() as connection:
    try:
        connection.execute(
            text("DELETE FROM customers WHERE 1=0")
        )
        print("WARNING: DELETE was allowed!")

    except SQLAlchemyError as error:
        print("SUCCESS: DELETE blocked!")
        print("Error:", error)