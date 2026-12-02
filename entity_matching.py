import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class EntityMatcher:

    def __init__(self, dataframe):

        self.df = dataframe.copy()

        self.entities = (
            self.df["State"]
            .dropna()
            .astype(str)
            .str.strip()
            .unique()
            .tolist()
        )

    def normalize_text(self, text):

        return (
            str(text)
            .lower()
            .strip()
            .replace("&", "and")
        )

    def find_similar_entities(self, threshold=0.50):

        if len(self.entities) < 2:
            return pd.DataFrame()

        normalized_entities = [
            self.normalize_text(entity)
            for entity in self.entities
        ]

        vectorizer = TfidfVectorizer(
            analyzer="char",
            ngram_range=(2, 4)
        )

        matrix = vectorizer.fit_transform(
            normalized_entities
        )

        similarity_matrix = cosine_similarity(matrix)

        matches = []

        for i in range(len(self.entities)):

            for j in range(i + 1, len(self.entities)):

                entity_1 = self.entities[i]
                entity_2 = self.entities[j]

                score = similarity_matrix[i][j]

                if score >= threshold:

                    if (
                        normalized_entities[i]
                        == normalized_entities[j]
                    ):
                        match_type = "Exact Duplicate"

                    elif score >= 0.65:
                        match_type = "Possible Match"

                    else:
                        match_type = "Similar Name"

                    matches.append({
                        "Entity 1": entity_1,
                        "Entity 2": entity_2,
                        "Similarity Score": round(
                            score,
                            4
                        ),
                        "Match Type": match_type
                    })

        results = pd.DataFrame(matches)

        if not results.empty:

            results = results.sort_values(
                "Similarity Score",
                ascending=False
            ).reset_index(drop=True)

        return results