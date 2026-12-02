import pandas as pd


class CoherentInformation:

    def __init__(self, dataframe):

        self.df = dataframe.copy()

    def search_by_state_and_year(
        self,
        state,
        academic_year
    ):

        state = str(state).strip()
        academic_year = str(academic_year).strip()

        result = self.df[
            (self.df["State"] == state) &
            (self.df["Academic Year"] == academic_year)
        ].copy()

        return result

    def search_by_state(self, state):

        state = str(state).strip()

        result = self.df[
            self.df["State"] == state
        ].copy()

        return result

    def search_by_year(self, academic_year):

        academic_year = str(academic_year).strip()

        result = self.df[
            self.df["Academic Year"] == academic_year
        ].copy()

        return result

    def get_coherent_summary(
        self,
        state,
        academic_year
    ):

        result = self.search_by_state_and_year(
            state,
            academic_year
        )

        if result.empty:

            return None

        row = result.iloc[0]

        summary = {
            "State": row["State"],
            "Academic Year": row["Academic Year"],
            "Institutions": row["Institutions"],
            "Approved Intake": row["Approved Intake"],
            "Enrollment": row["Enrollment"],
            "Vacant Seats": row["Vacant Seats"],
            "Vacancy %": row["Vacancy %"],
            "Source": row["Source"],
            "Data Level": row["Data Level"]
        }

        return summary