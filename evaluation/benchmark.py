"""Unit 6: DIVA quantitative system evaluation."""

import csv
import statistics
import sys

from pathlib import Path
from tempfile import TemporaryDirectory
from time import perf_counter

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import database
import assessment
import assessment_framework
import question_bank

from demo_scenario import (
    DEMO_ORGANIZATION,
    DEMO_SERVICE,
    get_demo_responses
)

RUNS = 30
TARGET_MS = 2000

EXPECTED = {
    1: (25.0, 80.0),
    2: (75.0, 100.0),
    3: (66.67, 100.0),
    4: (40.0, 83.33),
    5: (37.5, 80.0),
    6: (33.33, 100.0)
}

records = []
score_matches = 0
coverage_matches = 0
response_matches = 0

with TemporaryDirectory() as directory:

    db_path = Path(directory) / "benchmark.db"

    def test_connection():
        return database.get_connection(db_path)

    assessment.get_connection = test_connection
    assessment_framework.get_connection = test_connection
    question_bank.get_connection = test_connection

    assessment.initialize_database = (
        lambda: database.initialize_database(db_path)
    )

    assessment.initialize_system()

    for run in range(1, RUNS + 1):

        original = get_demo_responses()

        start = perf_counter()

        assessment_id = assessment.submit_assessment(
            DEMO_ORGANIZATION,
            DEMO_SERVICE,
            True,
            original
        )

        result = assessment.get_assessment(assessment_id)

        elapsed_ms = (perf_counter() - start) * 1000

        records.append({
            "run": run,
            "latency_ms": round(elapsed_ms, 3),
            "target_ms": TARGET_MS
        })

        assert len(result["dimension_results"]) == 6
        assert len(result["responses"]) == 36
        assert len(result["recommendations"]) == 26

        for item in result["dimension_results"]:

            score, coverage = EXPECTED[item["dimension_id"]]

            score_matches += (
                abs(item["dimension_score"] - score) < 0.01
            )

            coverage_matches += (
                abs(item["coverage"] - coverage) < 0.01
            )

        for item in result["responses"]:

            expected = original[item["question_id"]]

            response_matches += (
                item["response_value"] == expected["response_value"]
                and item["evidence"]
                == expected.get("evidence", "").strip()
            )

latencies = [record["latency_ms"] for record in records]

output = ROOT / "evaluation" / "performance_results.csv"

with output.open("w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["run", "latency_ms", "target_ms"]
    )
    writer.writeheader()
    writer.writerows(records)

print("=" * 58)
print("DIVA | UNIT 6 QUANTITATIVE SYSTEM EVALUATION")
print("=" * 58)

print(f"Assessment runs:       {RUNS}")
print("Questions per run:     36")
print("Dimensions per run:    6")
print("Recommendations:       26 per run")

print("\nPROCESSING LATENCY")
print(f"Mean:                  {statistics.mean(latencies):.3f} ms")
print(f"Median:                {statistics.median(latencies):.3f} ms")
print(f"Minimum:               {min(latencies):.3f} ms")
print(f"Maximum:               {max(latencies):.3f} ms")
print(f"Standard deviation:    {statistics.stdev(latencies):.3f} ms")
print(f"Target:                {TARGET_MS} ms")

within_target = sum(value < TARGET_MS for value in latencies)

print(f"Runs within target:    {within_target}/{RUNS}")

print("\nACCURACY AND PERSISTENCE")

for label, matches, total in [
    ("Dimension scores", score_matches, RUNS * 6),
    ("Coverage values", coverage_matches, RUNS * 6),
    ("Response records", response_matches, RUNS * 36)
]:
    print(
        f"{label:22} "
        f"{matches}/{total} ({matches / total * 100:.2f}%)"
    )

print("\nResults: evaluation/performance_results.csv")
print("=" * 58)
