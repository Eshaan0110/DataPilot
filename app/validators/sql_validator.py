
import sqlglot
from sqlglot import exp


def validate_sql(
    sql: str,
    allowed_tables: set[str],
) -> str:
    """Validate SQL before allowing database execution."""

    if not sql or not sql.strip():
        raise ValueError("SQL query cannot be empty.")

    try:
        statements = sqlglot.parse(sql, read="postgres")
    except sqlglot.errors.ParseError as error:
        raise ValueError("Invalid SQL syntax.") from error

    # Only one SQL statement is allowed.
    if len(statements) != 1:
        raise ValueError("Only one SQL statement is allowed.")

    parsed = statements[0]

    # Only SELECT queries are permitted.
    if not isinstance(parsed, exp.Select):
        raise ValueError("Only SELECT queries are allowed.")  # noqa: TRY004
    # Prevent SELECT INTO from creating new tables.
    if parsed.args.get("into") is not None:
        raise ValueError("SELECT INTO is not allowed.")

    # Check that all referenced tables exist in our database schema.
    allowed = {table.lower() for table in allowed_tables}

    cte_names = {
        cte.alias_or_name.lower()
        for cte in parsed.find_all(exp.CTE)
    }

    for table in parsed.find_all(exp.Table):
        table_name = table.name.lower()

        if table_name in cte_names:
            continue

        if table_name not in allowed:
            raise ValueError(
                f"Table '{table_name}' is not allowed."
            )

    return parsed.sql(dialect="postgres")
