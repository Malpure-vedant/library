import streamlit as st
import pandas as pd

# ---------------- CONFIG ----------------
st.set_page_config(
    page_title="Smart Library Management System",
    page_icon="",
    layout="wide"
)

# ---------------- LOAD DATA ----------------
@st.cache_data
def load_data():
    return pd.read_csv("library_dataset_random.csv")

df = load_data()

# ---------------- SIDEBAR ----------------
st.sidebar.title(" Library System")

menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Library Records",
        "Advanced Search",
        "Charts & Analytics",
        "Missing Book Monitor",
        "IoT Signal Analysis"
    ]
)

# ---------------- DASHBOARD ----------------
if menu == "Dashboard":
    st.title(" Library Dashboard")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric(" Total Books", len(df))
    c2.metric(" Present", (df["Status"] == "Present").sum())
    c3.metric(" Checked Out", (df["Status"] == "Checked Out").sum())
    c4.metric(" Missing", (df["Status"] == "Missing").sum())

    st.markdown("###  Book Status Distribution (Pie)")
    st.dataframe(df["Status"].value_counts().rename("Count"))

    st.markdown("###  Status Chart")
    st.bar_chart(df["Status"].value_counts())

# ---------------- RECORDS ----------------
elif menu == "Library Records":
    st.title(" Library Dataset")
    st.dataframe(df, use_container_width=True)

# ---------------- SEARCH ----------------
elif menu == "Advanced Search":
    st.title("🔍 Advanced Search")

    col1, col2, col3 = st.columns(3)

    with col1:
        title = st.text_input("Title")
        author = st.text_input("Author")

    with col2:
        category = st.selectbox("Category", ["All"] + sorted(df["Category"].unique()))
        status = st.selectbox("Status", ["All"] + df["Status"].unique().tolist())

    with col3:
        cabinet = st.selectbox("Cabinet", ["All"] + sorted(df["Cabinet"].astype(str)))

    filtered = df.copy()

    if title:
        filtered = filtered[filtered["Title"].str.contains(title, case=False)]
    if author:
        filtered = filtered[filtered["Author"].str.contains(author, case=False)]
    if category != "All":
        filtered = filtered[filtered["Category"] == category]
    if status != "All":
        filtered = filtered[filtered["Status"] == status]
    if cabinet != "All":
        filtered = filtered[filtered["Cabinet"].astype(str) == cabinet]

    st.dataframe(filtered, use_container_width=True)

    st.download_button(
        "⬇ Download CSV",
        filtered.to_csv(index=False),
        "filtered_books.csv",
        "text/csv"
    )

# ---------------- ANALYTICS ----------------
elif menu == "Charts & Analytics":
    st.title(" Analytics Dashboard")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader(" Books by Category")
        st.bar_chart(df["Category"].value_counts())

    with col2:
        st.subheader(" Books by Cabinet")
        st.bar_chart(df["Cabinet"].value_counts())

    st.subheader(" Activity Timeline")
    df["Timestamp"] = pd.to_datetime(df["Timestamp"])
    timeline = df.groupby(df["Timestamp"].dt.date).size()
    st.line_chart(timeline)

# ---------------- MISSING BOOKS ----------------
elif menu == "Missing Book Monitor":
    st.title(" Missing Books Alert")

    missing = df[df["Status"] == "Missing"]

    if missing.empty:
        st.success(" No missing books")
    else:
        st.error(f" {len(missing)} Missing Books Found")
        st.dataframe(missing, use_container_width=True)

# ---------------- IOT ----------------
elif menu == "IoT Signal Analysis":
    st.title("📡 IoT Signal Monitoring")

    weak = df[df["Signal_Strength"] < -55]

    st.subheader(" Weak Signal Books")
    st.dataframe(
        weak.sort_values("Signal_Strength"),
        use_container_width=True
    )

    st.subheader(" Signal Strength Trend")
    st.bar_chart(df["Signal_Strength"].value_counts())
