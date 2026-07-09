import os
import json
import numpy as np
import datetime

from data_loader import ProjectDataLoader
from feature_extractor import FeatureExtractor
from rag_engine import RAGEngine
from llm_agent import LLMReportGenerator


# ----------------------------
# JSON Serializer
# ----------------------------
def json_converter(obj):

    # NumPy integers
    if isinstance(obj, np.integer):
        return int(obj)

    # NumPy floats
    if isinstance(obj, np.floating):
        return float(obj)

    # NumPy booleans
    if isinstance(obj, np.bool_):
        return bool(obj)

    # NumPy arrays
    if isinstance(obj, np.ndarray):
        return obj.tolist()

    # NumPy strings
    if isinstance(obj, np.str_):
        return str(obj)

    # NumPy datetime
    if isinstance(obj, np.datetime64):
        return str(obj)

    # Python datetime
    if isinstance(obj, (datetime.datetime, datetime.date)):
        return obj.isoformat()

    raise TypeError(f"{type(obj)} is not JSON serializable")


# ----------------------------
# Load Workbook
# ----------------------------
loader = ProjectDataLoader("../data/S2P Project.xlsx")

workbook = loader.load_workbook()


# ----------------------------
# Feature Extraction
# ----------------------------
metrics = FeatureExtractor(workbook).extract()


# ----------------------------
# Business Rule Engine
# ----------------------------
result = RAGEngine(metrics).evaluate()


# ----------------------------
# Generate Executive Summary
# ----------------------------
report = LLMReportGenerator().generate(
    metrics,
    result
)


# ----------------------------
# Print Results
# ----------------------------
print("\n" + "=" * 80)
print("PROJECT METRICS")
print("=" * 80)

for key, value in metrics.items():
    print(f"{key}: {value}")

print("\n" + "=" * 80)
print("RAG RESULT")
print("=" * 80)

print(json.dumps(result, indent=4, default=json_converter))

print("\n" + "=" * 80)
print("EXECUTIVE SUMMARY")
print("=" * 80)

print(report)


# ----------------------------
# Save Weekly Report
# ----------------------------
output = {
    "project_name": metrics["project_name"],
    "metrics": metrics,
    "health": result,
    "executive_summary": report
}


output_dir = "../outputs/weekly_reports"

os.makedirs(output_dir, exist_ok=True)


filename = os.path.join(
    output_dir,
    f"{metrics['project_name']}.json"
)

with open(filename, "w", encoding="utf-8") as f:
    json.dump(
        output,
        f,
        indent=4,
        default=json_converter,
        ensure_ascii=False
    )


print("\n" + "=" * 80)
print(f"Weekly report saved successfully!")
print(filename)
print("=" * 80)