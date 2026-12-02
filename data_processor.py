import pandas as pd


# ============================================================
# FILE LOCATION
# ============================================================

FILE_PATH = "data/raw/aicte_engineering_colleges_seats.csv"


# ============================================================
# LOAD RAW DATA
# ============================================================

def load_raw_data():

    df = pd.read_csv(FILE_PATH)

    return df


# ============================================================
# TRANSFORM DATA
# ============================================================

def transform_data(df):

    records = []

    years = [
        "2013-14",
        "2014-15",
        "2015-16",
        "2016-17"
    ]

    for _, row in df.iterrows():

        state = row["State/ UT Name"]

        for year in years:

            institutions_column = f"{year} - Institutions"

            intake_column = f"{year} - Approved Intake"

            enrollment_column = f"{year} - Enrollment"

            vacancy_column = f"{year} - Vacancy%"

            institutions = row.get(
                institutions_column
            )

            approved_intake = row.get(
                intake_column
            )

            enrollment = row.get(
                enrollment_column
            )

            vacancy_percentage = row.get(
                vacancy_column
            )

            records.append({

                "State": state,

                "Academic Year": year,

                "Institutions": institutions,

                "Approved Intake": approved_intake,

                "Enrollment": enrollment,

                "Vacancy %": vacancy_percentage

            })

    return pd.DataFrame(records)


# ============================================================
# CLEAN DATA
# ============================================================

def clean_data(df):

    numeric_columns = [

        "Institutions",

        "Approved Intake",

        "Enrollment",

        "Vacancy %"

    ]

    for column in numeric_columns:

        df[column] = pd.to_numeric(

            df[column],

            errors="coerce"

        )

    df["State"] = (

        df["State"]

        .astype(str)

        .str.strip()

    )

    return df


# ============================================================
# MAIN PROGRAM
# ============================================================

if __name__ == "__main__":

    print("\nLoading AICTE dataset...")

    raw_df = load_raw_data()

    print("\nRAW DATA")

    print(raw_df.head())


    print("\nTransforming data...")

    processed_df = transform_data(raw_df)


    print("\nCleaning data...")

    processed_df = clean_data(processed_df)


    print("\nPROCESSED DATA")

    print(
        processed_df.head(20).to_string(
            index=False
        )
    )


    print("\nCOLUMNS")

    print(
        processed_df.columns.tolist()
    )


    print("\nNUMBER OF RECORDS")

    print(
        len(processed_df)
    )