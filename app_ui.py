import streamlit as st

pages = {
    "File": [
        st.Page("page_1.py", title="Page 1"),
        st.Page("page_2.py", title="Page 2")
    ]
}

pg = st.navigation(pages, position="top")
pg.run()