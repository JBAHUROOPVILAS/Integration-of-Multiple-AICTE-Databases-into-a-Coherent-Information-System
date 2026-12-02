import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class AISearchEngine:

    def __init__(self, dataframe):

        self.df = dataframe.copy()

        # Convert every column value to string
        for column in self.df.columns:

            self.df[column] = self.df[column].astype(str)

        # Create searchable text
        self.df["_search_text"] = self.df.apply(
            lambda row: " ".join(
                map(str, row.tolist())
            ),
            axis=1
        )

        # TF-IDF
        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            stop_words="english"
        )

        self.tfidf_matrix = self.vectorizer.fit_transform(
            self.df["_search_text"]
        )

    def search(self, query, top_n=10):

        if not query or not query.strip():

            return pd.DataFrame()

        query_vector = self.vectorizer.transform(
            [query]
        )

        similarity_scores = cosine_similarity(
            query_vector,
            self.tfidf_matrix
        ).flatten()

        results = self.df.copy()

        results["Similarity Score"] = similarity_scores

        results = results.sort_values(
            by="Similarity Score",
            ascending=False
        )

        results = results[
            results["Similarity Score"] > 0
        ]

        results = results.head(top_n)

        results = results.drop(
            columns=["_search_text"],
            errors="ignore"
        )

        return results