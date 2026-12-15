
from app.database.schema import get_database_schema
from app.llm.model import get_llm
from app.llm.prompts import sql_prompt
from app.llm.schemas import SQLGeneration


def build_sql_chain():
    """Build a structured SQL generation pipeline."""

    llm = get_llm().with_structured_output(SQLGeneration)

    return sql_prompt | llm



def generate_sql(
    question: str,
    chat_history: str = "",
    ) -> SQLGeneration:
    """Generate SQL using the current question and conversation context."""

    schema = get_database_schema()

    chain = build_sql_chain()

    return chain.invoke(
        {
            "schema": str(schema),
            "question": question,
            "chat_history": chat_history,
        }
    )
