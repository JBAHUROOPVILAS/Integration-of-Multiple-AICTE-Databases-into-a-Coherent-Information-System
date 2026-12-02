import pandas as pd


# =========================================================
# DATA QUALITY CHECKER
# =========================================================

def check_data_quality(df):

    issues = []

    # -----------------------------------------------------
    # 1. CHECK MISSING IMPORTANT VALUES
    # -----------------------------------------------------

    important_columns = [
        "State",
        "Academic Year",
        "Approved Intake"
    ]

    for column in important_columns:

        missing_rows = df[df[column].isna()]

        for index in missing_rows.index:

            issues.append({
                "Row": index,
                "Issue Type": "Missing Value",
                "Column": column,
                "Description": f"Missing value in {column}"
            })

    # -----------------------------------------------------
    # 2. CHECK NEGATIVE APPROVED INTAKE
    # -----------------------------------------------------

    invalid_intake = df[
        df["Approved Intake"] < 0
    ]

    for index in invalid_intake.index:

        issues.append({
            "Row": index,
            "Issue Type": "Invalid Value",
            "Column": "Approved Intake",
            "Description": "Approved Intake is negative"
        })

    # -----------------------------------------------------
    # 3. CHECK NEGATIVE ENROLLMENT
    # -----------------------------------------------------

    invalid_enrollment = df[
        df["Enrollment"] < 0
    ]

    for index in invalid_enrollment.index:

        issues.append({
            "Row": index,
            "Issue Type": "Invalid Value",
            "Column": "Enrollment",
            "Description": "Enrollment is negative"
        })

    # -----------------------------------------------------
    # 4. CHECK ENROLLMENT > APPROVED INTAKE
    # -----------------------------------------------------

    invalid_enrollment = df[
        (df["Enrollment"].notna()) &
        (df["Approved Intake"].notna()) &
        (df["Enrollment"] > df["Approved Intake"])
    ]

    for index in invalid_enrollment.index:

        issues.append({
            "Row": index,
            "Issue Type": "Inconsistency",
            "Column": "Enrollment",
            "Description":
                "Enrollment is greater than Approved Intake"
        })

    # -----------------------------------------------------
    # 5. CHECK NEGATIVE VACANT SEATS
    # -----------------------------------------------------

    invalid_vacancy = df[
        df["Vacant Seats"] < 0
    ]

    for index in invalid_vacancy.index:

        issues.append({
            "Row": index,
            "Issue Type": "Invalid Value",
            "Column": "Vacant Seats",
            "Description": "Vacant Seats is negative"
        })

    # -----------------------------------------------------
    # 6. CHECK VACANCY PERCENTAGE
    # -----------------------------------------------------

    invalid_percentage = df[
        (df["Vacancy %"] < 0) |
        (df["Vacancy %"] > 100)
    ]

    for index in invalid_percentage.index:

        issues.append({
            "Row": index,
            "Issue Type": "Invalid Value",
            "Column": "Vacancy %",
            "Description":
                "Vacancy percentage must be between 0 and 100"
        })

    # -----------------------------------------------------
    # 7. CHECK DUPLICATE STATE + ACADEMIC YEAR
    # -----------------------------------------------------

    duplicate_rows = df[
        df.duplicated(
            subset=[
                "State",
                "Academic Year"
            ],
            keep=False
        )
    ]

    for index in duplicate_rows.index:

        issues.append({
            "Row": index,
            "Issue Type": "Duplicate",
            "Column": "State + Academic Year",
            "Description":
                "Duplicate State and Academic Year combination"
        })

    # -----------------------------------------------------
    # CREATE RESULT DATAFRAME
    # -----------------------------------------------------

    issues_df = pd.DataFrame(issues)

    return issues_df