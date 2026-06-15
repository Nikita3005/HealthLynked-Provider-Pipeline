import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="HealthLynked Review Dashboard",
    layout="wide"
)

st.title("Provider Review Dashboard")

df = pd.read_json(
    "../outputs/audit_log.jsonl",
    lines=True
)

st.dataframe(df)

st.subheader("Summary")

st.write(
    "Total Records:",
    len(df)
)

st.write(
    "Auto Updates:",
    len(
        df[
            df["action"] ==
            "AUTO_UPDATE"
        ]
    )
)

st.write(
    "Human Reviews:",
    len(
        df[
            df["action"] ==
            "HUMAN_REVIEW"
        ]
    )
)