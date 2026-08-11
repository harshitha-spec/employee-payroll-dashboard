import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Employee Payroll Dashboard",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

.main-title {
    font-size: 42px;
    font-weight: 700;
    margin-bottom: 0;
}

.subtitle {
    font-size: 18px;
    color: #666;
    margin-top: 0;
}

.kpi-card {
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #ddd;
    text-align: center;
    background-color: #ffffff;
}

.kpi-title {
    font-size: 15px;
    color: #666;
}

.kpi-value {
    font-size: 30px;
    font-weight: 700;
}

.section-title {
    font-size: 26px;
    font-weight: 600;
    margin-top: 20px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# LOAD DATA
# =====================================================

df = pd.read_csv("employee_payroll.csv")


# =====================================================
# DATA CLEANING
# =====================================================

df = df.drop_duplicates()

df["Joining_Date"] = pd.to_datetime(
    df["Joining_Date"],
    errors="coerce"
)

df["Salary"] = pd.to_numeric(
    df["Salary"],
    errors="coerce"
)

df["Performance_Rating"] = pd.to_numeric(
    df["Performance_Rating"],
    errors="coerce"
)

df = df.dropna(
    subset=[
        "Employee_ID",
        "Employee_Name",
        "Department",
        "Salary"
    ]
)


# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.title("⚙️ Dashboard Filters")

departments = ["All"] + sorted(
    df["Department"].dropna().unique().tolist()
)

selected_department = st.sidebar.selectbox(
    "Department",
    departments
)

salary_min = int(df["Salary"].min())
salary_max = int(df["Salary"].max())

salary_range = st.sidebar.slider(
    "Salary Range",
    min_value=salary_min,
    max_value=salary_max,
    value=(salary_min, salary_max)
)


# =====================================================
# APPLY FILTERS
# =====================================================

filtered_df = df.copy()

if selected_department != "All":
    filtered_df = filtered_df[
        filtered_df["Department"] == selected_department
    ]

filtered_df = filtered_df[
    (filtered_df["Salary"] >= salary_range[0]) &
    (filtered_df["Salary"] <= salary_range[1])
]


# =====================================================
# HEADER
# =====================================================

st.markdown(
    '<p class="main-title">💼 Employee Payroll Dashboard</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">'
    'Interactive analysis of employee salaries, departments and performance'
    '</p>',
    unsafe_allow_html=True
)

st.divider()


# =====================================================
# KPI CALCULATIONS
# =====================================================

total_employees = filtered_df["Employee_ID"].nunique()

total_payroll = filtered_df["Salary"].sum()

average_salary = filtered_df["Salary"].mean()

highest_salary = filtered_df["Salary"].max()


# =====================================================
# KPI CARDS
# =====================================================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-title">Total Employees</div>
            <div class="kpi-value">{total_employees}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-title">Total Payroll</div>
            <div class="kpi-value">{total_payroll:,.0f}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col3:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-title">Average Salary</div>
            <div class="kpi-value">{average_salary:,.0f}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col4:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-title">Highest Salary</div>
            <div class="kpi-value">{highest_salary:,.0f}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


st.divider()


# =====================================================
# DEPARTMENT ANALYSIS
# =====================================================

st.markdown(
    '<p class="section-title">📊 Department Analysis</p>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)


with col1:

    department_salary = (
        filtered_df
        .groupby("Department")["Salary"]
        .sum()
        .sort_values(ascending=False)
    )

    fig, ax = plt.subplots()

    department_salary.plot(
        kind="bar",
        ax=ax
    )

    ax.set_title("Total Payroll by Department")
    ax.set_xlabel("Department")
    ax.set_ylabel("Total Payroll")

    plt.xticks(rotation=45)

    st.pyplot(fig)


with col2:

    department_count = (
        filtered_df
        .groupby("Department")["Employee_ID"]
        .nunique()
        .sort_values(ascending=False)
    )

    fig, ax = plt.subplots()

    department_count.plot(
        kind="bar",
        ax=ax
    )

    ax.set_title("Employees by Department")
    ax.set_xlabel("Department")
    ax.set_ylabel("Employees")

    plt.xticks(rotation=45)

    st.pyplot(fig)


# =====================================================
# SALARY ANALYSIS
# =====================================================

st.markdown(
    '<p class="section-title">💰 Salary Analysis</p>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)


with col1:

    fig, ax = plt.subplots()

    sns.histplot(
        filtered_df["Salary"],
        kde=True,
        ax=ax
    )

    ax.set_title("Salary Distribution")
    ax.set_xlabel("Salary")
    ax.set_ylabel("Employees")

    st.pyplot(fig)


with col2:

    avg_department_salary = (
        filtered_df
        .groupby("Department")["Salary"]
        .mean()
        .sort_values(ascending=False)
    )

    fig, ax = plt.subplots()

    avg_department_salary.plot(
        kind="bar",
        ax=ax
    )

    ax.set_title("Average Salary by Department")
    ax.set_xlabel("Department")
    ax.set_ylabel("Average Salary")

    plt.xticks(rotation=45)

    st.pyplot(fig)


# =====================================================
# PERFORMANCE ANALYSIS
# =====================================================

st.markdown(
    '<p class="section-title">⭐ Performance Analysis</p>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)


with col1:

    performance_count = (
        filtered_df["Performance_Rating"]
        .value_counts()
        .sort_index()
    )

    fig, ax = plt.subplots()

    performance_count.plot(
        kind="bar",
        ax=ax
    )

    ax.set_title("Employees by Performance Rating")
    ax.set_xlabel("Performance Rating")
    ax.set_ylabel("Employees")

    st.pyplot(fig)


with col2:

    fig, ax = plt.subplots()

    sns.scatterplot(
        data=filtered_df,
        x="Performance_Rating",
        y="Salary",
        ax=ax
    )

    ax.set_title("Performance vs Salary")
    ax.set_xlabel("Performance Rating")
    ax.set_ylabel("Salary")

    st.pyplot(fig)


# =====================================================
# TOP EMPLOYEES
# =====================================================

st.markdown(
    '<p class="section-title">🏆 Top Paid Employees</p>',
    unsafe_allow_html=True
)

top_employees = (
    filtered_df[
        [
            "Employee_ID",
            "Employee_Name",
            "Department",
            "Salary",
            "Performance_Rating"
        ]
    ]
    .sort_values(
        by="Salary",
        ascending=False
    )
    .head(5)
)

st.dataframe(
    top_employees,
    use_container_width=True,
    hide_index=True
)


# =====================================================
# COMPLETE EMPLOYEE DATA
# =====================================================

st.markdown(
    '<p class="section-title">👥 Employee Details</p>',
    unsafe_allow_html=True
)

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)


# =====================================================
# FOOTER
# =====================================================

st.divider()

st.caption(
    "Employee Payroll Dashboard | Built with Python, Pandas, "
    "Matplotlib, Seaborn and Streamlit"
)