import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import streamlit as st
from module3_text_to_sql.service import generate_sql
from module4_sql_executor.service import run_query

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI SQL Assistant",
    layout="centered"
)

# ---------------- HEADER ----------------
st.markdown(
    """
    <h1 style="text-align:center;">AI SQL Assistant</h1>
    <p style="text-align:center; color: gray;">
        Ask questions in natural language. The system generates SQL, explains it, and fetches results.
    </p>
    """,
    unsafe_allow_html=True
)

st.divider()

# ---------------- INPUT SECTION ----------------
st.subheader("Ask your question")

question = st.text_input(
    label="Natural language query",
    placeholder="Example: How many students are there?",
    label_visibility="collapsed"
)

with st.expander("Example questions"):
    st.markdown("""
    - Show students who scored more than 80  
    - How many students are there  
    - Show students from CSE department  
    """)

# ---------------- ACTION ----------------
if st.button("Generate SQL", width="stretch"):

    if not question.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Processing request..."):

            sql_query, explanation = generate_sql(question)

            # ----- INVALID / OUT-OF-SCHEMA -----
            if sql_query is None:
                st.error(explanation)

            # ----- VALID QUERY -----
            else:
                st.success("SQL generated successfully.")

                st.subheader("Generated SQL")
                st.code(sql_query, language="sql")

                st.subheader("Explanation")
                st.write(explanation)

                try:
                    result_df = run_query(sql_query)

                    st.subheader("Query Result")

                    if result_df.empty:
                        st.info("No records matched your query.")
                    else:
                        st.dataframe(result_df, width="stretch")

                        # -------- EXPORT FEATURE --------
                        st.download_button(
                            label="Download as CSV",
                            data=result_df.to_csv(index=False),
                            file_name="query_result.csv",
                            mime="text/csv",
                            width="stretch"
                        )

                except Exception as e:
                    st.error(f"SQL Execution Error: {e}")

# ---------------- FOOTER ----------------
st.divider()
st.markdown(
    "<p style='text-align:center; color: gray;'></p>",
    unsafe_allow_html=True
)
