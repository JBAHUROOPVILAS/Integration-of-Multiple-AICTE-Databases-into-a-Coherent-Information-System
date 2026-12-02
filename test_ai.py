import pandas as pd

from ai_engine import AISearchEngine


# Load integrated dataset
df = pd.read_csv(
    "data/processed/aicte_integrated_data.csv"
)


# Create AI search engine
engine = AISearchEngine(df)


# Test query
query = "Karnataka 2015-16"


# Search
results = engine.search(
    query,
    top_n=5
)


print()
print("======================================")
print("AI SEARCH TEST")
print("======================================")

print()
print("Query:")
print(query)

print()
print("Results:")

print(
    results[
        [
            "State",
            "Academic Year",
            "Institutions",
            "Approved Intake",
            "Enrollment",
            "Vacancy %",
            "Similarity Score"
        ]
    ].to_string(index=False)
)