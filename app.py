import streamlit as st
import pandas as pd
from db import csv_to_sqlite
from agent import create_agent
from utils import plot_data

st.set_page_config(page_title="AI SQL Analyst", layout="wide")

st.title("📊 AI SQL Data Analyst Agent")

uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.write("### Preview Data")
    st.dataframe(df.head())

    engine, table_name = csv_to_sqlite(uploaded_file)

    agent = create_agent(engine)

    query = st.text_input("Ask your question")

    if query:
        with st.spinner("Thinking..."):
            response = agent.run(query)

        st.subheader("💡 Answer")
        st.write(response)

        # Try visualization
        try:
            result_df = pd.read_sql("SELECT * FROM data_table LIMIT 10", engine)
            fig = plot_data(result_df)

            if fig:
                st.pyplot(fig)
        except:
            st.warning("Visualization not available")