import streamlit as st
import pandas as pd
import plotly.express as px
st.set_page_config(
    page_title="Student Performance Dashboard",
    layout="wide"
)

df = pd.read_csv("cleaned_students.csv")

st.sidebar.title("Sidebar")

page = st.sidebar.radio(
    "Select a Page",
    [
        "Home",
        "About Project",
        "Visualizations",
        "Data Storytelling",
        "Recommendations"
    ]
)

st.markdown("---")

if page == "Home":
    st.title("Student Performance Dashboard")
    st.markdown("""
    ### Dashboard Overview

    This dashboard provides an interactive analysis of student performance
    using multiple visualizations and storytelling techniques.
    """)
    st.image(
        "https://images.unsplash.com/photo-1522202176988-66273c2fd55f",
        use_container_width=True
    )
    
elif page == "About Project":

    st.title(" About Project")

    st.markdown("""
### Student Performance Analysis Dashboard

**Tools Used**

- Python
- Pandas
- Streamlit
- Plotly
- Matplotlib
- Seaborn

**Objective**

To analyze student performance through data cleaning, exploratory data analysis, visualization, and storytelling.

**Developed By**

Chaarudeashni Parthiban
""")

elif page == "Visualizations":

    st.title("Visualizations")
    col1, col2 = st.columns(2)

    with col1:
        avg_scores = df[["math_score", "reading_score", "writing_score"]].mean().reset_index()
        avg_scores.columns = ["Subject", "Average Score"]

        fig = px.bar(
            avg_scores,
            x="Subject",
            y="Average Score",
            color="Subject",
            title="Average Score by Subject",
            text_auto=".2f"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:
        gender_count = df["gender"].value_counts().reset_index()
        gender_count.columns = ["Gender", "Count"]

        fig = px.pie(
            gender_count,
            names="Gender",
            values="Count",
            title="Gender Distribution",
            hole=0.4
        )

        st.plotly_chart(fig, use_container_width=True)

    col3, col4 = st.columns(2)

    with col3:

        fig = px.box(
            df,
            x="lunch",
            y="math_score",
            color="lunch",
            title="Lunch Type vs Math Score"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col4:

        prep = df.groupby("test_preparation_course")[["math_score"]].mean().reset_index()

        fig = px.bar(
            prep,
            x="test_preparation_course",
            y="math_score",
            color="test_preparation_course",
            title="Effect of Test Preparation",
            text_auto=".2f"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Parental Education Analysis")

    parent = df.groupby("parental_level_of_education")[
        ["reading_score"]
    ].mean().reset_index()

    fig = px.bar(
        parent,
        x="parental_level_of_education",
        y="reading_score",
        color="reading_score",
        title="Reading Score by Parent Education"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Score Relationship")

    fig = px.scatter(
        df,
        x="reading_score",
        y="writing_score",
        color="gender",
        size="math_score",
        hover_data=["lunch"],
        title="Reading vs Writing Scores"
    )

    st.plotly_chart(fig, use_container_width=True)

elif page == "Data Storytelling":

    st.title("Data Storytelling")

    st.markdown("""
## Executive Summary

This dashboard analyzes the academic performance of students based on
gender, parental education, lunch type, and test preparation course.

The analysis reveals several factors that influence student success.
""")

    st.info("""
Female students generally perform better in Reading and Writing.
""")

    st.info("""
Students completing the test preparation course achieve higher scores.
""")

    st.info("""
Students with a standard lunch consistently perform better.
""")

    st.info("""
Reading and Writing scores are strongly correlated.
""")

    st.info("""
Higher parental education is associated with improved academic performance.
""")

    st.success("""
### Overall Conclusion

Academic performance depends on multiple factors including preparation,
family background, and socioeconomic conditions. These findings can help
educators design targeted interventions to improve student outcomes.
""")

elif page == "Recommendations":

    st.title("Recommendations")

    st.markdown("""
### Recommendations

- Encourage students to complete test preparation courses.

- Provide additional support for students with lower academic performance.

- Promote balanced learning across Mathematics, Reading, and Writing.

- Increase parental engagement in students' education.

- Use data-driven strategies to improve educational outcomes.
""")

