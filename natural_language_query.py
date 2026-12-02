import re
import pandas as pd


class NaturalLanguageQuery:

    def __init__(self, dataframe):

        self.df = dataframe.copy()

        # Get available states
        self.states = (
            self.df["State"]
            .dropna()
            .astype(str)
            .str.strip()
            .unique()
            .tolist()
        )

        # Get available academic years
        self.years = (
            self.df["Academic Year"]
            .dropna()
            .astype(str)
            .str.strip()
            .unique()
            .tolist()
        )

    def extract_state(self, query):

        query_lower = query.lower()

        # Sort longest names first
        # to avoid partial matching
        sorted_states = sorted(
            self.states,
            key=len,
            reverse=True
        )

        for state in sorted_states:

            if state.lower() in query_lower:

                return state

        return None

    def extract_year(self, query):

        # Find academic year such as:
        # 2015-16
        # 2017-18
        # 2020-21

        pattern = r"\b(20\d{2})[-–](\d{2})\b"

        match = re.search(
            pattern,
            query
        )

        if match:

            year = match.group(0)

            # Check whether the year exists
            for available_year in self.years:

                if available_year == year:

                    return available_year

        return None

    def parse_query(self, query):

        query = str(query).strip()

        state = self.extract_state(query)

        academic_year = self.extract_year(query)

        return {
            "State": state,
            "Academic Year": academic_year
        }

    def search(self, query):

        parsed = self.parse_query(query)

        state = parsed["State"]
        academic_year = parsed["Academic Year"]

        if state is None:

            return {
                "success": False,
                "message": "State/UT could not be identified.",
                "data": pd.DataFrame()
            }

        if academic_year is None:

            return {
                "success": False,
                "message": "Academic Year could not be identified.",
                "data": pd.DataFrame()
            }

        result = self.df[
            (self.df["State"] == state) &
            (self.df["Academic Year"] == academic_year)
        ].copy()

        if result.empty:

            return {
                "success": False,
                "message": "No matching information found.",
                "data": result
            }

        return {
            "success": True,
            "message": "Coherent information found.",
            "data": result,
            "State": state,
            "Academic Year": academic_year
        }