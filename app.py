import streamlit as st
import pandas as pd

from parser import parse_fix_message


st.set_page_config(page_title="FIX Decoder")

st.title("FIX Message Decoder")


fix_input = st.text_area(
    "Paste FIX Message / Logs",
    height=300
)


if st.button("Decode FIX Message"):

    parsed_data = parse_fix_message(fix_input)

    df = pd.DataFrame(parsed_data)

    st.dataframe(
        df,
        use_container_width=True
    )