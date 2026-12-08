import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Customer Segmentation Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("Customer Segmentation and Association Mining Dashboard")
st.write("Analyze customer behavior and product associations.")

# Load project data
try:
    rfm = pd.read_csv("rfm_segments.csv")
    segment_profile = pd.read_csv("segment_profile.csv")
    rules = pd.read_csv("top_association_rules.csv")
except FileNotFoundError as e:
    st.error(f"Required file not found: {e.filename}")
    st.info("Please upload all three CSV files into the same GitHub repository as app.py.")
    st.stop()

# Navigation
st.sidebar.title("Navigation")

page = st.sidebar.selectbox(
    "Select Dashboard Section",
    [
        "Overview",
        "Customer Segmentation",
        "Segment Profiles",
        "Association Rules"
    ]
)

if page == "Overview":
    st.header("Project Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Customers", len(rfm))
    col2.metric("Customer Segments", rfm["Cluster"].nunique())
    col3.metric("Association Rules", len(rules))

    st.success("Dashboard data loaded successfully!")

    st.subheader("Project Objectives")
    st.write("- Identify customer segments using K-Means.")
    st.write("- Analyze customer purchasing behavior.")
    st.write("- Discover product associations using Apriori.")

elif page == "Customer Segmentation":
    st.header("Customer Segmentation")

    fig = px.scatter(
        rfm,
        x="Recency",
        y="Monetary",
        color=rfm["Cluster"].astype(str),
        title="Customer Segmentation Scatter Plot",
        labels={"color": "Cluster"}
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Customer Data")
    st.dataframe(rfm.head(20), use_container_width=True)

elif page == "Segment Profiles":
    st.header("Customer Segment Profiles")

    profile = segment_profile.copy()

    if "Unnamed: 0" in profile.columns:
        profile = profile.rename(columns={"Unnamed: 0": "Cluster"})

    metric = st.selectbox(
        "Select Metric",
        ["Recency", "Frequency", "Monetary"]
    )

    fig = px.bar(
        profile,
        x="Cluster",
        y=metric,
        color="Cluster",
        title=f"Customer Segments by {metric}"
    )

    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(profile, use_container_width=True)

elif page == "Association Rules":
    st.header("Top Association Rules")

    st.dataframe(rules, use_container_width=True)

    if "lift" in rules.columns and "Rule" in rules.columns:
        fig = px.bar(
            rules,
            x="lift",
            y="Rule",
            orientation="h",
            title="Top Association Rules by Lift"
        )

        st.plotly_chart(fig, use_container_width=True)
