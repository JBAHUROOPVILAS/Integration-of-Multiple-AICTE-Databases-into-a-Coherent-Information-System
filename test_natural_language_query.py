import pandas as pd

from natural_language_query import NaturalLanguageQuery


df = pd.read_csv(
    "data/processed/aicte_integrated_data.csv"
)


system = NaturalLanguageQuery(df)


queries = [
    "Karnataka 2015-16",
    "Show Karnataka engineering colleges 2015-16",
    "Andhra Pradesh 2014-15"
]


print()
print("==========================================")
print("NATURAL LANGUAGE QUERY TEST")
print("==========================================")
print()


for query in queries:

    print("Query:")
    print(query)

    result = system.search(query)

    print()

    if result["success"]:

        print("State:")
        print(result["State"])

        print(
            "Academic Year:"
        )
        print(result["Academic Year"])

        print()

        print(
            result["data"].to_string(
                index=False
            )
        )

    else:

        print(
            "Message:",
            result["message"]
        )

    print()
    print("------------------------------------------")
    print()