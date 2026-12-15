
import pytest

from app.validators.sql_validator import validate_sql


ALLOWED_TABLES = {
    "customers",
    "products",
    "orders",
    "order_items",
}


def test_valid_select_query():
    sql = "SELECT name FROM customers"

    result = validate_sql(sql, ALLOWED_TABLES)

    assert "SELECT" in result.upper()


def test_reject_delete_query():
    sql = "DELETE FROM customers"

    with pytest.raises(ValueError):
        validate_sql(sql, ALLOWED_TABLES)


def test_reject_unknown_table():
    sql = "SELECT * FROM passwords"

    with pytest.raises(ValueError):
        validate_sql(sql, ALLOWED_TABLES)


def test_reject_multiple_statements():
    sql = "SELECT * FROM customers; DROP TABLE customers"

    with pytest.raises(ValueError):
        validate_sql(sql, ALLOWED_TABLES)


def test_reject_empty_query():
    with pytest.raises(ValueError):
        validate_sql("", ALLOWED_TABLES)
