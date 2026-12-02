import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.metrics import precision_score, recall_score, f1_score


EVALUATION_FILE = (
    "data/processed/entity_matching_evaluation.csv"
)


def calculate_similarity(entity_1, entity_2):

    entities = [
        str(entity_1).lower().strip(),
        str(entity_2).lower().strip()
    ]

    vectorizer = TfidfVectorizer(
        analyzer="char",
        ngram_range=(2, 4)
    )

    matrix = vectorizer.fit_transform(
        entities
    )

    similarity = cosine_similarity(
        matrix[0:1],
        matrix[1:2]
    )[0][0]

    return similarity


def evaluate_entity_matching():

    df = pd.read_csv(
        EVALUATION_FILE
    )

    threshold = 0.50

    actual = []
    predicted = []
    scores = []

    for _, row in df.iterrows():

        entity_1 = row["Entity 1"]
        entity_2 = row["Entity 2"]

        expected = int(
            row["Expected Match"]
        )

        score = calculate_similarity(
            entity_1,
            entity_2
        )

        prediction = (
            1 if score >= threshold
            else 0
        )

        actual.append(expected)
        predicted.append(prediction)
        scores.append(score)

    df["Similarity Score"] = [
        round(score, 4)
        for score in scores
    ]

    df["Predicted Match"] = predicted

    precision = precision_score(
        actual,
        predicted,
        zero_division=0
    )

    recall = recall_score(
        actual,
        predicted,
        zero_division=0
    )

    f1 = f1_score(
        actual,
        predicted,
        zero_division=0
    )

    print()
    print("==========================================")
    print("ENTITY MATCHING EVALUATION")
    print("==========================================")
    print()

    print(
        df.to_string(index=False)
    )

    print()
    print("------------------------------------------")

    print(
        f"Similarity Threshold: {threshold}"
    )

    print(
        f"Precision: {precision:.2f}"
    )

    print(
        f"Recall: {recall:.2f}"
    )

    print(
        f"F1 Score: {f1:.2f}"
    )

    print("------------------------------------------")
    print()


if __name__ == "__main__":

    evaluate_entity_matching()