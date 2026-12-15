from sqlalchemy import text
from app.core.database import engine

def execute_query(sql:str) -> list[dict]:
    """Execute a validated, read only SQL query"""

    with engine.connect() as connection:
        with connection.begin():
            connection.execute(
                text("SET TRANSACTION READ ONLY ")
            )

            connection.execute(
                text("SET LOCAL statement_timeout = '10s'")
            )

            result = connection.execute(text(sql))

            rows = [
                dict(row)
                for row in result.mappings().fetchmany(500)
]

            return rows