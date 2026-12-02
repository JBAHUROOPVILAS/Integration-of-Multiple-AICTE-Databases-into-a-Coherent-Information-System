import pandas as pd

from ai_engine import AISearchEngine
from entity_matching import EntityMatcher


def evaluate_ai_search(df):

    engine = AISearchEngine(df)

    test_queries = [
        "Karnataka 2015-16",
        "Andhra Pradesh 2014-15",
        "Karnataka engineering colleges",
        "All India 2021-22"
    ]

    results = []

    for query in test_queries:

        search_results = engine.search(
            query,
            top_n=5
        )

        if search_results.empty:

            results.append({
                "Query": query,
                "Results Found": 0,
                "Top Similarity Score": 0
            })

        else:

            results.append({
                "Query": query,
                "Results Found": len(search_results),
                "Top Similarity Score": round(
                    search_results.iloc[0]["Similarity Score"],
                    4
                )
            })

    return pd.DataFrame(results)


def evaluate_entity_matching(df):

    matcher = EntityMatcher(df)

    matches = matcher.find_similar_entities(
        threshold=0.50
    )

    total_entities = len(matcher.entities)

    if matches.empty:

        possible_matches = 0
        similar_names = 0

    else:

        possible_matches = len(
            matches[
                matches["Match Type"] == "Possible Match"
            ]
        )

        similar_names = len(
            matches[
                matches["Match Type"] == "Similar Name"
            ]
        )

    return {
        "Total Unique Entities": total_entities,
        "Potential Similar Entities": len(matches),
        "Possible Matches": possible_matches,
        "Similar Names": similar_names
    }


if __name__ == "__main__":

    df = pd.read_csv(
        "data/processed/aicte_integrated_data.csv"
    )

    print()
    print("==========================================")
    print("AI / ML EVALUATION")
    print("==========================================")

    print()
    print("AI SEARCH EVALUATION")
    print("------------------------------------------")

    search_results = evaluate_ai_search(df)

    print(
        search_results.to_string(index=False)
    )

    print()
    print("ENTITY MATCHING EVALUATION")
    print("------------------------------------------")

    entity_results = evaluate_entity_matching(df)

    for key, value in entity_results.items():

        print(
            f"{key}: {value}"
        )

    print()
    print("==========================================")