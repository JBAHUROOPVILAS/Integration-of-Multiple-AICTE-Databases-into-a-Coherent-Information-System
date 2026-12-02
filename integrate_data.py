import pandas as pd


# ==========================================
# FILE PATHS
# ==========================================

DATASET_1 = "data/raw/aicte_engineering_colleges_seats.csv"
DATASET_2 = "data/raw/aicte_vacant_seats_2017_2021.csv"

OUTPUT_FILE = "data/processed/aicte_integrated_data.csv"


# ==========================================
# PROCESS DATASET 1
# ==========================================

def process_dataset_1():

    df = pd.read_csv(DATASET_1)

    years = [
        "2013-14",
        "2014-15",
        "2015-16",
        "2016-17"
    ]

    records = []

    for _, row in df.iterrows():

        state = row["State/ UT Name"]

        for year in years:

            institutions = row.get(
                f"{year} - Institutions",
                None
            )

            approved_intake = row.get(
                f"{year} - Approved Intake",
                None
            )

            enrollment = row.get(
                f"{year} - Enrollment",
                None
            )

            vacancy_percentage = row.get(
                f"{year} - Vacancy%",
                None
            )

            # Dataset 1 does not provide actual vacant-seat counts.
            # Therefore, keep Vacant Seats empty.
            vacant_seats = None

            records.append({
                "State": state,
                "Academic Year": year,
                "Institutions": institutions,
                "Approved Intake": approved_intake,
                "Enrollment": enrollment,
                "Vacant Seats": vacant_seats,
                "Vacancy %": vacancy_percentage,
                "Source": "Dataset 1",
                "Data Level": "State/UT"
            })

    return pd.DataFrame(records)


# ==========================================
# PROCESS DATASET 2
# ==========================================

def process_dataset_2():

    df = pd.read_csv(DATASET_2)

    records = []

    for _, row in df.iterrows():

        academic_year = row["Academic Year"]

        approved_intake = row["Total Approved Intake"]

        vacant_seats = row["Vacant Seats"]

        # Calculate vacancy percentage
        if pd.notna(approved_intake) and approved_intake != 0:

            vacancy_percentage = (
                vacant_seats / approved_intake
            ) * 100

        else:

            vacancy_percentage = None

        records.append({
            "State": "All India",
            "Academic Year": academic_year,
            "Institutions": None,
            "Approved Intake": approved_intake,
            "Enrollment": None,
            "Vacant Seats": vacant_seats,
            "Vacancy %": vacancy_percentage,
            "Source": "Dataset 2",
            "Data Level": "All India"
        })

    return pd.DataFrame(records)


# ==========================================
# INTEGRATE DATASETS
# ==========================================

def integrate_datasets():

    print("Processing Dataset 1...")

    dataset_1 = process_dataset_1()

    print("Processing Dataset 2...")

    dataset_2 = process_dataset_2()

    print("Combining datasets...")

    integrated = pd.concat(
        [dataset_1, dataset_2],
        ignore_index=True
    )

    # ======================================
    # CONVERT NUMERIC COLUMNS
    # ======================================

    numeric_columns = [
        "Institutions",
        "Approved Intake",
        "Enrollment",
        "Vacant Seats",
        "Vacancy %"
    ]

    for column in numeric_columns:

        integrated[column] = pd.to_numeric(
            integrated[column],
            errors="coerce"
        )

    # ======================================
    # CLEAN STATE NAMES
    # ======================================

    integrated["State"] = (
        integrated["State"]
        .astype(str)
        .str.strip()
    )

    # ======================================
    # SORT DATA
    # ======================================

    integrated = integrated.sort_values(
        by=["Academic Year", "State"]
    )

    # ======================================
    # SAVE
    # ======================================

    integrated.to_csv(
        OUTPUT_FILE,
        index=False
    )

    # ======================================
    # DISPLAY RESULTS
    # ======================================

    print()
    print("==========================================")
    print("DATA INTEGRATION COMPLETED")
    print("==========================================")

    print()
    print("Output File:")
    print(OUTPUT_FILE)

    print()
    print("Total Rows:")
    print(len(integrated))

    print()
    print("Columns:")
    print(integrated.columns.tolist())

    print()
    print("Dataset Sources:")
    print(
        integrated["Source"].value_counts()
    )

    print()
    print("Data Levels:")
    print(
        integrated["Data Level"].value_counts()
    )

    print()
    print("First 10 Rows:")

    print(
        integrated.head(10).to_string(
            index=False
        )
    )


# ==========================================
# RUN
# ==========================================

if __name__ == "__main__":

    integrate_datasets()