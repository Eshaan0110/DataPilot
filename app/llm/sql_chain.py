
from app.database.schema import get_database_schema
from app.llm.model import get_llm
from app.llm.prompts import sql_prompt
from app.llm.schemas import SQLGeneration


def build_sql_chain():
    """Build a structured SQL generation pipeline."""

    llm = get_llm().with_structured_output(SQLGeneration)

    return sql_prompt | llm


def generate_sql(question: str) -> SQLGeneration:
    """Generate SQL and an explanation from a user question."""

    schema = get_database_schema()

    chain = build_sql_chain()

    return chain.invoke(
        {
            "schema": str(schema),
            "question": question,
        }
    )
