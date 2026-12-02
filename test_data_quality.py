import pandas as pd

from data_quality import check_data_quality


# =========================================================
# LOAD INTEGRATED DATA
# =========================================================

df = pd.read_csv(
    "data/processed/aicte_integrated_data.csv"
)


# =========================================================
# RUN DATA QUALITY CHECK
# =========================================================

issues = check_data_quality(df)


# =========================================================
# DISPLAY RESULTS
# =========================================================

print()
print("======================================")
print("DATA QUALITY TEST")
print("======================================")

print()
print("Total Records:")
print(len(df))

print()
print("Total Issues Found:")
print(len(issues))

print()

if issues.empty:

    print("✅ No data quality issues found.")

else:

    print("Issues Found:")

    print(
        issues.to_string(index=False)
    )

    print()
    print("Issues by Type:")

    print(
        issues["Issue Type"]
        .value_counts()
        .to_string()
    )