from pydantic import BaseModel, Field


class SQLGeneration(BaseModel):
    """Structured response returned by the SQL generation model"""

    sql: str = Field(
        description="A valid PostgreSQL SELECT query."
    )

    explanation: str = Field(
        description="A brief explanation of what the SQL query does."
    )
