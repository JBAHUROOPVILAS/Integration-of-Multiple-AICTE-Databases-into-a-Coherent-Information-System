import pandas as pd

from entity_matching import EntityMatcher


df = pd.read_csv(
    "data/processed/aicte_integrated_data.csv"
)

matcher = EntityMatcher(df)

matches = matcher.find_similar_entities(
    threshold=0.50
)

print()
print("==========================================")
print("AI ENTITY MATCHING TEST")
print("==========================================")
print()

print("Total Unique Entities:")
print(len(matcher.entities))

print()

print("Potential Similar Entities:")
print(len(matches))

print()

if matches.empty:

    print("No similar entities found.")

else:

    print(matches.to_string(index=False))

print()
print("==========================================")
print("MATCH TYPE SUMMARY")
print("==========================================")
print()

if not matches.empty:

    print(
        matches["Match Type"]
        .value_counts()
        .to_string()
    )