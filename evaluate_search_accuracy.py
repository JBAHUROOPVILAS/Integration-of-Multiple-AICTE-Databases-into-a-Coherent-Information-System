import pandas as pd

from ai_engine import AISearchEngine


DATA_FILE = "data/processed/aicte_integrated_data.csv"
EVALUATION_FILE = "data/processed/ai_search_evaluation.csv"


def evaluate_search():

    df = pd.read_csv(DATA_FILE)

    evaluation_df = pd.read_csv(EVALUATION_FILE)

    engine = AISearchEngine(df)

    results = []

    for _, test in evaluation_df.iterrows():

        query = test["Query"]

        expected_state = str(
            test["Expected State"]
        ).strip()

        # Properly handle missing academic year
        if pd.isna(test["Expected Academic Year"]):
            expected_year = ""
        else:
            expected_year = str(
                test["Expected Academic Year"]
            ).strip()

        # Search
        search_results = engine.search(
            query,
            top_n=5
        )

        if search_results.empty:

            results.append({
                "Query": query,
                "Expected State": expected_state,
                "Expected Year": expected_year,
                "Found State": "",
                "Found Year": "",
                "Found": False,
                "Correct": False,
                "Top Similarity": 0
            })

            continue

        top_result = search_results.iloc[0]

        found_state = str(
            top_result["State"]
        ).strip()

        found_year = str(
            top_result["Academic Year"]
        ).strip()

        # State must match
        state_correct = (
            found_state == expected_state
        )

        # If no year was specified,
        # do NOT check the year.
        if expected_year == "":
            correct = state_correct

        else:
            correct = (
                state_correct
                and found_year == expected_year
            )

        results.append({
            "Query": query,
            "Expected State": expected_state,
            "Expected Year": expected_year,
            "Found State": found_state,
            "Found Year": found_year,
            "Found": True,
            "Correct": correct,
            "Top Similarity": round(
                float(
                    top_result["Similarity Score"]
                ),
                4
            )
        })

    results_df = pd.DataFrame(results)

    total_tests = len(results_df)

    correct_tests = int(
        results_df["Correct"].sum()
    )

    accuracy = (
        correct_tests / total_tests * 100
        if total_tests > 0
        else 0
    )

    print()
    print("==========================================")
    print("AI SEARCH ACCURACY EVALUATION")
    print("==========================================")
    print()

    print(
        results_df.to_string(index=False)
    )

    print()
    print("------------------------------------------")

    print(
        f"Total Test Queries: {total_tests}"
    )

    print(
        f"Correct Results: {correct_tests}"
    )

    print(
        f"Incorrect Results: "
        f"{total_tests - correct_tests}"
    )

    print(
        f"Accuracy: {accuracy:.2f}%"
    )

    print("------------------------------------------")
    print()


if __name__ == "__main__":

    evaluate_search()