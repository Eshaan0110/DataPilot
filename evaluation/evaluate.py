
import json
import time
from decimal import Decimal
from pathlib import Path

from app.services.query_service import answer_question

# --------------------------------------------------
# 1. FILE LOCATIONS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

BENCHMARK_FILE = BASE_DIR / "benchmark.json"
REPORT_FILE = BASE_DIR / "evaluation_report.json"


# --------------------------------------------------
# 2. RESULT NORMALIZATION
# --------------------------------------------------

def normalize_value(value):
    """Convert values into JSON-compatible representations."""

    if isinstance(value, Decimal):
        return float(value)

    return value


def normalize_results(results: list[dict]) -> list[dict]:
    """Normalize result values and sort rows for comparison."""

    normalized = []

    for row in results:
        normalized_row = {
            key: normalize_value(value)
            for key, value in row.items()
        }

        normalized.append(normalized_row)

    return sorted(
        normalized,
        key=lambda row: json.dumps(
            row,
            sort_keys=True,
            default=str,
        ),
    )


def results_match(actual: list[dict], expected: list[dict]) -> bool:
    """Compare actual and expected database results."""

    actual_normalized = normalize_results(actual)
    expected_normalized = normalize_results(expected)

    # Compare exact results, including column names.
    if actual_normalized == expected_normalized:
        return True

    # Compare values while ignoring column aliases.
    # This is a diagnostic check, not a full semantic SQL evaluation.
    if len(actual_normalized) != len(expected_normalized):
        return False

    actual_values = sorted(
        [
            json.dumps(
                sorted(row.values(), key=str),
                default=str,
            )
            for row in actual_normalized
        ]
    )

    expected_values = sorted(
        [
            json.dumps(
                sorted(row.values(), key=str),
                default=str,
            )
            for row in expected_normalized
        ]
    )

    return actual_values == expected_values


# --------------------------------------------------
# 3. EVALUATE ONE QUESTION
# --------------------------------------------------

def evaluate_question(test_case: dict) -> dict:
    """Execute and evaluate one benchmark question."""

    question = test_case["question"]
    expected = test_case["expected_result"]

    start_time = time.perf_counter()

    try:
        response = answer_question(question)

        latency = time.perf_counter() - start_time

        if "error" in response:
            return {
                "id": test_case["id"],
                "question": question,
                "execution_success": False,
                "exact_match": False,
                "value_match": False,
                "latency": latency,
                "expected_result": expected,
                "actual_result": None,
                "error": response["error"],
            }

        actual = response["results"]

        exact_match = (
            normalize_results(actual)
            == normalize_results(expected)
        )

        value_match = results_match(actual, expected)

        return {
            "id": test_case["id"],
            "question": question,
            "execution_success": True,
            "exact_match": exact_match,
            "value_match": value_match,
            "latency": latency,
            "expected_result": expected,
            "actual_result": actual,
            "generated_sql": response.get("sql"),
        }

    except Exception as error:  # noqa: BLE001
        latency = time.perf_counter() - start_time

        return {
            "id": test_case["id"],
            "question": question,
            "execution_success": False,
            "exact_match": False,
            "value_match": False,
            "latency": latency,
            "expected_result": expected,
            "actual_result": None,
            "error": str(error),
        }


# --------------------------------------------------
# 4. RUN COMPLETE BENCHMARK
# --------------------------------------------------

def run_evaluation():
    """Run all benchmark questions and generate a report."""

    with open(BENCHMARK_FILE, "r", encoding="utf-8") as file:
        benchmark = json.load(file)

    results = []

    print("\nStarting DataPilot evaluation...\n")

    for test_case in benchmark:

        print(f"Testing: {test_case['question']}")

        result = evaluate_question(test_case)

        results.append(result)

        status = (
            "PASS"
            if result["value_match"]
            else "FAIL"
        )

        print(
            f"{status} | "
            f"Execution: {result['execution_success']} | "
            f"Exact match: {result['exact_match']} | "
            f"Value match: {result['value_match']} | "
            f"Latency: {result['latency']:.2f}s"
        )

        if not result["value_match"]:

            print("\nExpected:")
            print(
                json.dumps(
                    result["expected_result"],
                    indent=2,
                    default=str,
                )
            )

            print("\nActual:")
            print(
                json.dumps(
                    result["actual_result"],
                    indent=2,
                    default=str,
                )
            )

            if "error" in result:
                print("\nError:", result["error"])

        print("-" * 60)

    # --------------------------------------------------
    # 5. CALCULATE METRICS
    # --------------------------------------------------

    total = len(results)

    if total == 0:
        print("Benchmark contains no test cases.")
        return

    successful = sum(
        result["execution_success"]
        for result in results
    )

    exact_matches = sum(
        result["exact_match"]
        for result in results
    )

    value_matches = sum(
        result["value_match"]
        for result in results
    )

    average_latency = sum(
        result["latency"]
        for result in results
    ) / total

    execution_rate = successful / total * 100
    exact_accuracy = exact_matches / total * 100
    value_accuracy = value_matches / total * 100

    # --------------------------------------------------
    # 6. GENERATE REPORT
    # --------------------------------------------------

    report = {
        "total_questions": total,
        "execution_successes": successful,
        "exact_matches": exact_matches,
        "value_matches": value_matches,
        "execution_success_rate": round(execution_rate, 2),
        "exact_accuracy": round(exact_accuracy, 2),
        "value_accuracy": round(value_accuracy, 2),
        "average_latency_seconds": round(average_latency, 2),
        "individual_results": results,
    }

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        json.dump(
            report,
            file,
            indent=4,
            default=str,
        )

    # --------------------------------------------------
    # 7. DISPLAY SUMMARY
    # --------------------------------------------------

    print("\n========== DATAPILOT EVALUATION ==========")

    print(f"Total questions: {total}")
    print(f"Execution success rate: {execution_rate:.2f}%")
    print(f"Exact answer accuracy: {exact_accuracy:.2f}%")
    print(f"Value-based accuracy: {value_accuracy:.2f}%")
    print(f"Average latency: {average_latency:.2f}s")

    print(f"\nDetailed report saved to: {REPORT_FILE}")


# --------------------------------------------------
# 8. ENTRY POINT
# --------------------------------------------------

if __name__ == "__main__":
    run_evaluation()
