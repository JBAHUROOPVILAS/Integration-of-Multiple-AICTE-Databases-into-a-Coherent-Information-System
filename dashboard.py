import streamlit as st
import pandas as pd
import plotly.express as px

from data_quality import check_data_quality


# PAGE CONFIGURATION


st.set_page_config(
    page_title="AICTE Coherent Information",
    page_icon="🎓",
    layout="wide"
)



# LOGIN DETAILS


USERNAME = "admin"
PASSWORD = "admin123"



# LOGIN FUNCTION


def login():

    st.title("🎓 AICTE Coherent Information System")

    st.subheader("Login")

    username = st.text_input("Username")

    password = st.text_input(
        "Password",
        type="password"
    )

    login_button = st.button("Login")

    if login_button:

        if username == USERNAME and password == PASSWORD:

            st.session_state["logged_in"] = True
            st.success("Login successful!")
            st.rerun()

        else:

            st.error("Invalid username or password.")


# =========================================================
# LOAD INTEGRATED DATA
# =========================================================

DATA_PATH = "data/processed/aicte_integrated_data.csv"


@st.cache_data
def load_data():

    df = pd.read_csv(DATA_PATH)

    # Convert numeric columns
    numeric_columns = [
        "Institutions",
        "Approved Intake",
        "Enrollment",
        "Vacant Seats",
        "Vacancy %"
    ]

    for column in numeric_columns:

        if column in df.columns:

            df[column] = pd.to_numeric(
                df[column],
                errors="coerce"
            )

    # Clean text columns
    df["State"] = (
        df["State"]
        .astype(str)
        .str.strip()
    )

    df["Academic Year"] = (
        df["Academic Year"]
        .astype(str)
        .str.strip()
    )

    df["Source"] = (
        df["Source"]
        .astype(str)
        .str.strip()
    )

    df["Data Level"] = (
        df["Data Level"]
        .astype(str)
        .str.strip()
    )

    return df


# =========================================================
# DASHBOARD
# =========================================================

# =========================================================
# DASHBOARD
# =========================================================

def dashboard_page(df):

    st.title("📊 AICTE Coherent Information Dashboard")

    st.write(
        "Integrated analysis of AICTE engineering education datasets."
    )

    st.info(
        "State/UT data is available for 2013-14 to 2016-17, "
        "while All India data is available for 2017-18 to 2021-22."
    )

    # =====================================================
    # FILTERS
    # =====================================================

    st.sidebar.header("🔎 Filters")

    available_years = sorted(
        df["Academic Year"].unique()
    )

    selected_year = st.sidebar.selectbox(
        "Academic Year",
        ["All"] + available_years
    )

    available_levels = sorted(
        df["Data Level"].unique()
    )

    selected_level = st.sidebar.selectbox(
        "Data Level",
        ["All"] + available_levels
    )

    # Start with complete dataset
    filtered_df = df.copy()

    # Academic Year filter
    if selected_year != "All":

        filtered_df = filtered_df[
            filtered_df["Academic Year"] == selected_year
        ]

    # Data Level filter
    if selected_level != "All":

        filtered_df = filtered_df[
            filtered_df["Data Level"] == selected_level
        ]

    # =====================================================
    # STATE / UT FILTER
    # =====================================================

    if selected_level in ["All", "State/UT"]:

        state_options = sorted(
            df[
                df["Data Level"] == "State/UT"
            ]["State"].unique()
        )

        selected_state = st.sidebar.selectbox(
            "State / UT",
            ["All"] + state_options
        )

        if selected_state != "All":

            filtered_df = filtered_df[
                filtered_df["State"] == selected_state
            ]

    # =====================================================
    # SEPARATE DATA LEVELS
    # =====================================================

    state_df = filtered_df[
        filtered_df["Data Level"] == "State/UT"
    ].copy()

    all_india_df = filtered_df[
        filtered_df["Data Level"] == "All India"
    ].copy()

    # =====================================================
    # STATE / UT STATISTICS
    # =====================================================

    if not state_df.empty:

        st.subheader("🇮🇳 State/UT Statistics")

        col1, col2, col3, col4 = st.columns(4)

        state_institutions = (
            state_df["Institutions"]
            .dropna()
            .mean()
        )

        state_intake = (
            state_df["Approved Intake"]
            .dropna()
            .mean()
        )

        state_enrollment = (
            state_df["Enrollment"]
            .dropna()
            .mean()
        )

        state_vacancy = (
            state_df["Vacancy %"]
            .dropna()
            .mean()
        )

        with col1:

            st.metric(
                "Average Institutions",
                f"{state_institutions:,.0f}"
                if pd.notna(state_institutions)
                else "N/A"
            )

        with col2:

            st.metric(
                "Average Approved Intake",
                f"{state_intake:,.0f}"
                if pd.notna(state_intake)
                else "N/A"
            )

        with col3:

            st.metric(
                "Average Enrollment",
                f"{state_enrollment:,.0f}"
                if pd.notna(state_enrollment)
                else "N/A"
            )

        with col4:

            st.metric(
                "Average Vacancy %",
                f"{state_vacancy:.2f}%"
                if pd.notna(state_vacancy)
                else "N/A"
            )

        st.divider()

        # =================================================
        # STATE / UT CHARTS
        # =================================================

        st.subheader("📊 State/UT Analysis")

        # -----------------------------------------------
        # Institutions by State
        # -----------------------------------------------

        state_institutions_chart = (
            state_df
            .groupby("State", as_index=False)["Institutions"]
            .mean()
            .sort_values(
                "Institutions",
                ascending=False
            )
        )

        if not state_institutions_chart.empty:

            fig1 = px.bar(
                state_institutions_chart,
                x="State",
                y="Institutions",
                title="Average Engineering Institutions by State/UT"
            )

            fig1.update_layout(
                xaxis_title="State / UT",
                yaxis_title="Institutions"
            )

            st.plotly_chart(
                fig1,
                use_container_width=True
            )

        # -----------------------------------------------
        # Approved Intake vs Enrollment
        # -----------------------------------------------

        comparison_df = (
            state_df
            .groupby(
                "Academic Year",
                as_index=False
            )[
                [
                    "Approved Intake",
                    "Enrollment"
                ]
            ]
            .sum()
        )

        if not comparison_df.empty:

            comparison_long = comparison_df.melt(
                id_vars="Academic Year",
                value_vars=[
                    "Approved Intake",
                    "Enrollment"
                ],
                var_name="Metric",
                value_name="Value"
            )

            fig2 = px.bar(
                comparison_long,
                x="Academic Year",
                y="Value",
                color="Metric",
                barmode="group",
                title="Approved Intake vs Enrollment"
            )

            st.plotly_chart(
                fig2,
                use_container_width=True
            )

        # -----------------------------------------------
        # Vacancy Trend
        # -----------------------------------------------

        vacancy_trend = (
            state_df
            .groupby(
                "Academic Year",
                as_index=False
            )["Vacancy %"]
            .mean()
        )

        if not vacancy_trend.empty:

            fig3 = px.line(
                vacancy_trend,
                x="Academic Year",
                y="Vacancy %",
                markers=True,
                title="Average State/UT Vacancy Percentage"
            )

            fig3.update_layout(
                yaxis_title="Vacancy %"
            )

            st.plotly_chart(
                fig3,
                use_container_width=True
            )

    # =====================================================
    # ALL INDIA STATISTICS
    # =====================================================

    if not all_india_df.empty:

        st.subheader("🌐 All India Statistics")

        col1, col2, col3 = st.columns(3)

        all_india_intake = (
            all_india_df["Approved Intake"]
            .dropna()
            .mean()
        )

        all_india_vacant = (
            all_india_df["Vacant Seats"]
            .dropna()
            .mean()
        )

        all_india_vacancy = (
            all_india_df["Vacancy %"]
            .dropna()
            .mean()
        )

        with col1:

            st.metric(
                "Average Approved Intake",
                f"{all_india_intake:,.0f}"
                if pd.notna(all_india_intake)
                else "N/A"
            )

        with col2:

            st.metric(
                "Average Vacant Seats",
                f"{all_india_vacant:,.0f}"
                if pd.notna(all_india_vacant)
                else "N/A"
            )

        with col3:

            st.metric(
                "Average Vacancy %",
                f"{all_india_vacancy:.2f}%"
                if pd.notna(all_india_vacancy)
                else "N/A"
            )

        st.divider()

        # =================================================
        # ALL INDIA CHARTS
        # =================================================

        st.subheader("📈 All India Analysis")

        # -----------------------------------------------
        # Approved Intake
        # -----------------------------------------------

        fig4 = px.bar(
            all_india_df,
            x="Academic Year",
            y="Approved Intake",
            title="All India Approved Intake"
        )

        fig4.update_layout(
            xaxis_title="Academic Year",
            yaxis_title="Approved Intake"
        )

        st.plotly_chart(
            fig4,
            use_container_width=True
        )

        # -----------------------------------------------
        # Vacant Seats
        # -----------------------------------------------

        fig5 = px.bar(
            all_india_df,
            x="Academic Year",
            y="Vacant Seats",
            title="All India Vacant Seats"
        )

        fig5.update_layout(
            xaxis_title="Academic Year",
            yaxis_title="Vacant Seats"
        )

        st.plotly_chart(
            fig5,
            use_container_width=True
        )

        # -----------------------------------------------
        # Vacancy Percentage
        # -----------------------------------------------

        fig6 = px.line(
            all_india_df,
            x="Academic Year",
            y="Vacancy %",
            markers=True,
            title="All India Vacancy Percentage Trend"
        )

        fig6.update_layout(
            xaxis_title="Academic Year",
            yaxis_title="Vacancy %"
        )

        st.plotly_chart(
            fig6,
            use_container_width=True
        )

    # =====================================================
    # NO DATA
    # =====================================================

    if filtered_df.empty:

        st.warning(
            "No data available for the selected filters."
        )

# =========================================================
# DATA QUALITY
# =========================================================

def data_quality_page(df):

    st.title("🔍 Data Quality Analysis")

    st.write(
        "This module identifies potential inconsistencies "
        "and invalid records in the integrated AICTE dataset."
    )

    # Run data quality checks
    issues = check_data_quality(df)

    # =====================================================
    # SUMMARY
    # =====================================================

    total_records = len(df)

    total_issues = len(issues)

    valid_records = total_records - total_issues

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Total Records",
            f"{total_records:,}"
        )

    with col2:

        st.metric(
            "Issues Detected",
            f"{total_issues:,}"
        )

    with col3:

        st.metric(
            "Records Without Issues",
            f"{valid_records:,}"
        )

    st.divider()

    # =====================================================
    # RESULTS
    # =====================================================

    if issues.empty:

        st.success(
            "✅ No data quality issues were detected."
        )

    else:

        st.warning(
            f"⚠️ {total_issues} potential "
            "data-quality issues detected."
        )

        st.subheader("📋 Detected Issues")

        st.dataframe(
            issues,
            use_container_width=True
        )

        # =================================================
        # ISSUE SUMMARY
        # =================================================

        st.subheader("📊 Issues by Type")

        issue_summary = (
            issues["Issue Type"]
            .value_counts()
            .reset_index()
        )

        issue_summary.columns = [
            "Issue Type",
            "Count"
        ]

        st.dataframe(
            issue_summary,
            use_container_width=True
        )

        # =================================================
        # EXPLANATION
        # =================================================

        st.subheader("ℹ️ Explanation")

        st.write(
            """
            The system checks the integrated dataset for
            potential data-quality problems such as:

            • Missing important values

            • Invalid numerical values

            • Enrollment greater than approved intake

            • Negative vacant seats

            • Invalid vacancy percentages

            • Duplicate State and Academic Year records

            Detected records are flagged for review rather
            than automatically modifying the original data.
            """
        )
# =========================================================
# DATA EXPLORER
# =========================================================

def data_explorer(df):

    st.title("📋 Data Explorer")

    st.write(
        "Explore the integrated AICTE dataset."
    )

    # Filters
    col1, col2 = st.columns(2)

    with col1:

        source_filter = st.selectbox(
            "Source",
            ["All"] + sorted(
                df["Source"].unique()
            )
        )

    with col2:

        level_filter = st.selectbox(
            "Data Level",
            ["All"] + sorted(
                df["Data Level"].unique()
            )
        )

    explorer_df = df.copy()

    if source_filter != "All":

        explorer_df = explorer_df[
            explorer_df["Source"] == source_filter
        ]

    if level_filter != "All":

        explorer_df = explorer_df[
            explorer_df["Data Level"] == level_filter
        ]

    st.write(
        f"Showing {len(explorer_df)} records"
    )

    st.dataframe(
        explorer_df,
        use_container_width=True
    )




def ai_search(df):

    from ai_engine import AISearchEngine

    st.title("🤖 AI Search")

    st.write(
        "Search AICTE information using "
        "TF-IDF and cosine similarity."
    )

    st.info(
        "The system ranks records according to "
        "their relevance to your search query."
    )

    # Create AI search engine
    engine = AISearchEngine(df)

    # Search box
    search_query = st.text_input(
        "🔎 Enter your search query",
        placeholder="Example: Karnataka 2015-16"
    )

    # Number of results
    top_n = st.slider(
        "Number of results",
        min_value=1,
        max_value=20,
        value=5
    )

    if search_query:

        results = engine.search(
            search_query,
            top_n=top_n
        )

        if results.empty:

            st.warning(
                "No relevant results found."
            )

        else:

            st.success(
                f"{len(results)} relevant records found."
            )

            # Format similarity score
            results["Similarity Score"] = (
                results["Similarity Score"]
                .round(4)
            )

            # Display results
            st.dataframe(
                results,
                use_container_width=True
            )

            # Show top result
            top_result = results.iloc[0]

            st.subheader("🎯 Most Relevant Result")

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric(
                    "State",
                    top_result["State"]
                )

            with col2:

                st.metric(
                    "Academic Year",
                    top_result["Academic Year"]
                )

            with col3:

                st.metric(
                    "Similarity Score",
                    f"{top_result['Similarity Score']:.4f}"
                )

    else:

        st.info(
            "Try searching for:"
        )

        st.write(
            """
            • Karnataka 2015-16

            • Andhra Pradesh

            • 2016-17 engineering colleges

            • high vacancy

            • All India 2021-22
            """
        )
# =========================================================
# ENTITY MATCHING
# =========================================================

def entity_matching_page(df):

    from entity_matching import EntityMatcher

    st.title("🤖 AI Entity Matching")

    st.write(
        "This module identifies State/UT names that have "
        "similar textual patterns using AI-based similarity analysis."
    )

    st.info(
        "The system uses character-level TF-IDF and cosine "
        "similarity to identify potentially similar entity names."
    )

    # Create entity matcher
    matcher = EntityMatcher(df)

    # Find similar entities
    threshold = st.slider(
        "Similarity Threshold",
        min_value=0.30,
        max_value=0.90,
        value=0.50,
        step=0.05
    )

    matches = matcher.find_similar_entities(
        threshold=threshold
    )

    # =====================================================
    # SUMMARY
    # =====================================================

    total_entities = len(matcher.entities)
    total_matches = len(matches)

    if not matches.empty:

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

    else:

        possible_matches = 0
        similar_names = 0

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Unique Entities",
            f"{total_entities:,}"
        )

    with col2:

        st.metric(
            "Potential Matches",
            f"{total_matches:,}"
        )

    with col3:

        st.metric(
            "Possible Matches",
            f"{possible_matches:,}"
        )

    st.divider()

    # =====================================================
    # RESULTS
    # =====================================================

    st.subheader("🔎 Similar Entity Results")

    if matches.empty:

        st.success(
            "✅ No similar entities were found "
            "above the selected similarity threshold."
        )

    else:

        st.warning(
            f"⚠️ {total_matches} potentially similar "
            "entities found."
        )

        st.dataframe(
            matches,
            use_container_width=True
        )

        # =================================================
        # MATCH TYPE SUMMARY
        # =================================================

        st.subheader("📊 Match Type Summary")

        match_summary = (
            matches["Match Type"]
            .value_counts()
            .reset_index()
        )

        match_summary.columns = [
            "Match Type",
            "Count"
        ]

        st.dataframe(
            match_summary,
            use_container_width=True
        )

    # =====================================================
    # METHODOLOGY
    # =====================================================

    st.subheader("🧠 AI Matching Methodology")

    st.write(
        """
        The Entity Matching module follows these steps:

        1. Extract unique State/UT entities from the integrated dataset.

        2. Normalize entity names by converting them to lowercase
           and removing unnecessary formatting differences.

        3. Convert entity names into character-level TF-IDF features.

        4. Calculate cosine similarity between entity names.

        5. Apply the selected similarity threshold.

        6. Classify the results as:
           • Possible Match
           • Similar Name

        The system flags similar entities for review rather than
        automatically declaring them as duplicates.
        """
    )

    st.subheader("⚠️ Important")

    st.write(
        "A high similarity score does not necessarily mean that "
        "two entities are the same. Similar names can belong to "
        "different entities, so the results should be reviewed "
        "before merging records."
    )
    # =========================================================
# COHERENT INFORMATION
# =========================================================

def coherent_information_page(df):

    from coherent_information import CoherentInformation

    st.title("🔗 Coherent Information")

    st.write(
        "Retrieve standardized AICTE information for a "
        "specific State/UT and Academic Year."
    )

    st.info(
        "This module retrieves related information from the "
        "integrated AICTE dataset and presents it together "
        "in a coherent format."
    )

    system = CoherentInformation(df)

    # =====================================================
    # FILTERS
    # =====================================================

    col1, col2 = st.columns(2)

    with col1:

        states = sorted(
            df[
                df["Data Level"] == "State/UT"
            ]["State"]
            .dropna()
            .unique()
            .tolist()
        )

        selected_state = st.selectbox(
            "Select State / UT",
            states
        )

    with col2:

        years = sorted(
            df[
                df["State"] == selected_state
            ]["Academic Year"]
            .dropna()
            .unique()
            .tolist()
        )

        selected_year = st.selectbox(
            "Select Academic Year",
            years
        )

    # =====================================================
    # SEARCH
    # =====================================================

    if st.button(
        "🔎 Fetch Coherent Information",
        use_container_width=True
    ):

        result = system.get_coherent_summary(
            selected_state,
            selected_year
        )

        if result is None:

            st.warning(
                "No information found for the selected "
                "State/UT and Academic Year."
            )

        else:

            st.success(
                "✅ Coherent information retrieved successfully."
            )

            st.divider()

            st.subheader(
                f"📍 {result['State']} — "
                f"{result['Academic Year']}"
            )

            # =================================================
            # KEY METRICS
            # =================================================

            col1, col2, col3, col4 = st.columns(4)

            with col1:

                institutions = result["Institutions"]

                st.metric(
                    "Institutions",
                    f"{institutions:,.0f}"
                    if pd.notna(institutions)
                    else "N/A"
                )

            with col2:

                intake = result["Approved Intake"]

                st.metric(
                    "Approved Intake",
                    f"{intake:,.0f}"
                    if pd.notna(intake)
                    else "N/A"
                )

            with col3:

                enrollment = result["Enrollment"]

                st.metric(
                    "Enrollment",
                    f"{enrollment:,.0f}"
                    if pd.notna(enrollment)
                    else "N/A"
                )

            with col4:

                vacancy = result["Vacancy %"]

                st.metric(
                    "Vacancy",
                    f"{vacancy:.2f}%"
                    if pd.notna(vacancy)
                    else "N/A"
                )

            st.divider()

            # =================================================
            # DETAILED INFORMATION
            # =================================================

            st.subheader("📋 Detailed Information")

            details = pd.DataFrame({
                "Field": [
                    "State / UT",
                    "Academic Year",
                    "Institutions",
                    "Approved Intake",
                    "Enrollment",
                    "Vacant Seats",
                    "Vacancy %",
                    "Source",
                    "Data Level"
                ],
                "Value": [
                    result["State"],
                    result["Academic Year"],
                    result["Institutions"],
                    result["Approved Intake"],
                    result["Enrollment"],
                    result["Vacant Seats"],
                    result["Vacancy %"],
                    result["Source"],
                    result["Data Level"]
                ]
            })

            st.dataframe(
                details,
                use_container_width=True,
                hide_index=True
            )

            st.subheader("ℹ️ Data Source")

            st.write(
                f"Information retrieved from {result['Source']} "
                f"at the {result['Data Level']} level."
            )

            if pd.isna(result["Vacant Seats"]):

                st.caption(
                    "Actual vacant-seat count is not available "
                    "in this source dataset. The reported vacancy "
                    "percentage is preserved."
                )
# =========================================================
# NATURAL LANGUAGE QUERY
# =========================================================

def natural_language_query_page(df):

    from natural_language_query import NaturalLanguageQuery

    st.title("🧠 Natural Language Query")

    st.write(
        "Ask questions about AICTE information using "
        "natural language."
    )

    st.info(
        "The system identifies the State/UT and Academic Year "
        "from your query and retrieves the corresponding "
        "coherent information."
    )

    system = NaturalLanguageQuery(df)

    # =====================================================
    # SEARCH
    # =====================================================

    query = st.text_input(
        "🔎 Enter your query",
        placeholder=(
            "Example: Show Karnataka engineering colleges 2015-16"
        )
    )

    st.caption(
        "Examples: Karnataka 2015-16 | "
        "Show Andhra Pradesh engineering colleges 2014-15"
    )

    if st.button(
        "🧠 Process Query",
        use_container_width=True
    ):

        if not query.strip():

            st.warning(
                "Please enter a query."
            )

        else:

            result = system.search(query)

            # =================================================
            # SUCCESS
            # =================================================

            if result["success"]:

                st.success(
                    "✅ Coherent information found."
                )

                # ---------------------------------------------
                # Detected Information
                # ---------------------------------------------

                st.subheader("🔍 Query Understanding")

                col1, col2 = st.columns(2)

                with col1:

                    st.metric(
                        "Detected State / UT",
                        result["State"]
                    )

                with col2:

                    st.metric(
                        "Detected Academic Year",
                        result["Academic Year"]
                    )

                st.divider()

                # ---------------------------------------------
                # Retrieved Information
                # ---------------------------------------------

                st.subheader(
                    "📊 Retrieved Coherent Information"
                )

                result_df = result["data"].copy()

                st.dataframe(
                    result_df,
                    use_container_width=True,
                    hide_index=True
                )

                # ---------------------------------------------
                # Key Metrics
                # ---------------------------------------------

                row = result_df.iloc[0]

                st.subheader("📌 Key Information")

                col1, col2, col3, col4 = st.columns(4)

                with col1:

                    value = row["Institutions"]

                    st.metric(
                        "Institutions",
                        f"{value:,.0f}"
                        if pd.notna(value)
                        else "N/A"
                    )

                with col2:

                    value = row["Approved Intake"]

                    st.metric(
                        "Approved Intake",
                        f"{value:,.0f}"
                        if pd.notna(value)
                        else "N/A"
                    )

                with col3:

                    value = row["Enrollment"]

                    st.metric(
                        "Enrollment",
                        f"{value:,.0f}"
                        if pd.notna(value)
                        else "N/A"
                    )

                with col4:

                    value = row["Vacancy %"]

                    st.metric(
                        "Vacancy %",
                        f"{value:.2f}%"
                        if pd.notna(value)
                        else "N/A"
                    )

                # ---------------------------------------------
                # Source
                # ---------------------------------------------

                st.subheader("📚 Source Information")

                st.write(
                    f"Source: **{row['Source']}**"
                )

                st.write(
                    f"Data Level: **{row['Data Level']}**"
                )

                if pd.isna(row["Vacant Seats"]):

                    st.caption(
                        "Actual vacant-seat count is not available "
                        "in this source dataset. The reported "
                        "vacancy percentage is preserved."
                    )

            # =================================================
            # FAILURE
            # =================================================

            else:

                st.error(
                    f"❌ {result['message']}"
                )

                st.info(
                    "Try a query containing both a State/UT "
                    "and an Academic Year."
                )
# =========================================================
# AI / ML EVALUATION
# =========================================================

def ai_evaluation_page():

    st.title("📈 AI / ML Evaluation")

    st.write(
        "Evaluation results of the AI and Machine Learning "
        "components used in the AICTE Coherent Information System."
    )

    # =====================================================
    # AI SEARCH
    # =====================================================

    st.subheader("🤖 AI Search Evaluation")

    st.info(
        "AI Search was evaluated using 4 predefined test queries."
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Test Queries",
            "4"
        )

    with col2:

        st.metric(
            "Correct Results",
            "4"
        )

    with col3:

        st.metric(
            "Test Accuracy",
            "100%"
        )

    st.write(
        "The evaluation checks whether the top-ranked result "
        "matches the expected State/UT and, when specified, "
        "the expected Academic Year."
    )

    search_results = pd.DataFrame({
        "Query": [
            "Karnataka 2015-16",
            "Andhra Pradesh 2014-15",
            "Karnataka engineering colleges",
            "All India 2021-22"
        ],
        "Correct": [
            "Yes",
            "Yes",
            "Yes",
            "Yes"
        ],
        "Top Similarity": [
            0.4417,
            0.4812,
            0.4413,
            0.6985
        ]
    })

    st.dataframe(
        search_results,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # =====================================================
    # ENTITY MATCHING
    # =====================================================

    st.subheader("🧠 Entity Matching Evaluation")

    st.info(
        "Entity Matching was evaluated using 6 labeled "
        "matching and non-matching entity pairs."
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "Precision",
            "75%"
        )

    with col2:

        st.metric(
            "Recall",
            "100%"
        )

    with col3:

        st.metric(
            "F1 Score",
            "86%"
        )

    with col4:

        st.metric(
            "Threshold",
            "0.50"
        )

    entity_results = pd.DataFrame({
        "Entity 1": [
            "Arunachal Pradesh",
            "Andhra Pradesh",
            "Karnataka",
            "Andhra Pradesh",
            "Arunachal Pradesh",
            "Karnataka"
        ],
        "Entity 2": [
            "Arunachal Pradesh",
            "Andhra Pradesh",
            "Karnataka",
            "Madhya Pradesh",
            "Himachal Pradesh",
            "Kerala"
        ],
        "Expected Match": [
            "Yes",
            "Yes",
            "Yes",
            "No",
            "No",
            "No"
        ],
        "Similarity Score": [
            1.0000,
            1.0000,
            1.0000,
            0.4736,
            0.6150,
            0.0000
        ],
        "Predicted Match": [
            "Yes",
            "Yes",
            "Yes",
            "No",
            "Yes",
            "No"
        ]
    })

    st.dataframe(
        entity_results,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # =====================================================
    # INTERPRETATION
    # =====================================================

    st.subheader("📊 Evaluation Interpretation")

    st.write(
        """
        AI Search:

        The AI Search module achieved 100% accuracy on the
        four predefined evaluation queries. This result applies
        only to the manually created evaluation set.

        Entity Matching:

        The Entity Matching module achieved 75% precision,
        100% recall and an F1 score of 86% on the six labeled
        entity pairs.

        One false positive occurred because Arunachal Pradesh
        and Himachal Pradesh have similar textual patterns.
        This demonstrates that textual similarity alone does
        not guarantee that two entities represent the same
        real-world entity.
        """
    )

    st.warning(
        "⚠️ These evaluation results are based on small "
        "manually created test datasets and should not be "
        "interpreted as general performance on all possible "
        "AICTE queries or entities."
    )
# =========================================================
# ABOUT PROJECT
# =========================================================

def about_project():

    st.title("ℹ️ About the Project")

    st.subheader(
        "Integration of Multiple Databases of AICTE "
        "in order to fetch Coherent Information"
    )

    st.write(
        "This project integrates information from multiple "
        "AICTE datasets into a standardized structure."
    )

    st.subheader("🎯 Objective")

    st.write(
        "The objective is to combine information from "
        "multiple AICTE data sources and provide coherent "
        "and easily accessible information."
    )

    st.subheader("🧠 AI / ML Scope")

    st.write(
        """
        Future AI/ML capabilities can include:

        • Entity matching
        • Duplicate detection
        • Data inconsistency detection
        • Intelligent search
        • Natural language queries
        • Data quality analysis
        """
    )

    st.subheader("📊 Integrated Datasets")

    st.write(
        """
        Dataset 1:
        State/UT-wise AICTE approved engineering colleges,
        approved intake and enrollment information
        from 2013-14 to 2016-17.

        Dataset 2:
        All India approved intake and vacant seats
        from 2017-18 to 2021-22.
        """
    )

    st.subheader("🛠 Technology Stack")

    st.write(
        """
        • Python
        • Pandas
        • Streamlit
        • Plotly
        • Scikit-learn
        • AI / Machine Learning
        """
    )


# =========================================================
# MAIN PROGRAM
# =========================================================

if "logged_in" not in st.session_state:

    st.session_state["logged_in"] = False


if not st.session_state["logged_in"]:

    login()

else:

    # Load integrated data
    df = load_data()

    # -----------------------------------------------------
    # SIDEBAR
    # -----------------------------------------------------

    st.sidebar.title("🎓 AICTE System")

    st.sidebar.success(
        "Logged in as admin"
    )

    page = st.sidebar.radio(
        "Navigation",
        [
            "📊 Dashboard",
            "🔍 Data Explorer",
            "🤖 AI Search",
            "🔍 Data Quality",
            "🤖 Entity Matching",
            "🔗 Coherent Information",
            "🧠 Natural Language Query",
            "📈 AI/ML Evaluation",
            "ℹ️ About Project"
        ]
    )

    st.sidebar.divider()

    if st.sidebar.button("Logout"):

        st.session_state["logged_in"] = False
        st.rerun()

    # -----------------------------------------------------
    # PAGE ROUTING
    # -----------------------------------------------------

    if page == "📊 Dashboard":

        dashboard_page(df)

    elif page == "🔍 Data Explorer":

        data_explorer(df)

    elif page == "🤖 AI Search":

        ai_search(df)

    elif page == "🔍 Data Quality":

        data_quality_page(df)

    elif page == "🤖 Entity Matching":

        entity_matching_page(df)

    elif page == "🔗 Coherent Information":

        coherent_information_page(df)   

    elif page == "🧠 Natural Language Query":

        natural_language_query_page(df) 

    elif page == "📈 AI/ML Evaluation":

        ai_evaluation_page()

    elif page == "ℹ️ About Project":

        about_project()