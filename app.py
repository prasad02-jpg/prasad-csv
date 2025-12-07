import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page settings
st.set_page_config(page_title="Prasad Smart Data App", layout="wide")

st.title("Prasad's Smart Data Analyzer")
st.write("Upload a CSV file and interact with your data.")

# --- Session State Setup ---
if "df" not in st.session_state:
    st.session_state.df = None

# --- Sidebar ---
st.sidebar.header("Actions")
action = st.sidebar.radio("Select an option:", ["Upload File", "View Data", "Visualize"])

# --- Upload Section ---
if action == "Upload File":
    file = st.file_uploader("Upload a CSV file", type="csv")
    if file:
        df = pd.read_csv(file)
        st.session_state.df = df
        st.success("File uploaded successfully!")
        st.write(df.head())

# --- View Data Section ---
elif action == "View Data":
    if st.session_state.df is None:
        st.error("No data uploaded yet!")
    else:
        st.subheader("Data Preview")
        st.dataframe(st.session_state.df)

        st.subheader("Basic Statistics")
        st.write(st.session_state.df.describe())

# --- Visualization Section ---
elif action == "Visualize":
    if st.session_state.df is None:
        st.error("Upload data first!")
    else:
        df = st.session_state.df

        numeric_cols = df.select_dtypes(include="number").columns.tolist()

        if len(numeric_cols) < 2:
            st.warning("Need at least 2 numeric columns for visualization.")
        else:
            x = st.selectbox("Select X-axis", numeric_cols)
            y = st.selectbox("Select Y-axis", numeric_cols)

            fig, ax = plt.subplots()
            ax.plot(df[x], df[y])
            ax.set_xlabel(x)
            ax.set_ylabel(y)
            ax.set_title(f"{y} vs {x}")

            st.pyplot(fig)
