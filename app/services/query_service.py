
import logging

from sqlalchemy.exc import SQLAlchemyError

from app.database.schema import get_database_schema
from app.database.executor import execute_query
from app.llm.sql_chain import generate_sql
from app.validators.sql_validator import validate_sql
from app.services.analysis_service import generate_insights


logger = logging.getLogger(__name__)


def answer_question(
    question: str,
    chat_history: str = "",
) -> dict:
    """Convert a question into SQL, validate it, and execute it."""

    try:
        # 1. Retrieve database schema.
        schema = get_database_schema()

        # 2. Generate SQL using Gemini.
        generated = generate_sql(question, chat_history)

        # 3. Check whether Gemini could generate a query.
        if not generated.sql or not generated.sql.strip():
            return {
                "question": question,
                "error": generated.explanation,
            }

        # 4. Validate the generated SQL.
        validated_sql = validate_sql(
            generated.sql,
            set(schema.keys()),
        )

        # 4. Execute the validated SQL.
        results = execute_query(validated_sql)
        insights = generate_insights(question, results)

        # 5. Return the complete response.
        return {
            "question": question,
            "sql": validated_sql,
            "explanation": generated.explanation,
            "results": results,
            "insights": insights,
        }

    except ValueError as error:
        return {
            "question": question,
            "error": str(error),
        }

    except SQLAlchemyError:
        logger.exception("Database operation failed")

        return {
            "question": question,
            "error": "The database could not execute the query.",
        }

    except Exception:
        logger.exception("Unexpected DataPilot error")

        return {
            "question": question,
            "error": "Something went wrong while processing your question.",
        }
