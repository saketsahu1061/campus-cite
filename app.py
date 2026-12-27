import streamlit as st
from src.rag import load_pipeline, run_with_telemetry

st.set_page_config(page_title="CampusCite", layout="centered")
st.title("CampusCite")
st.caption("Private syllabus assistant with PDF page references for every answer.")


@st.cache_resource
def get_pipeline():
    return load_pipeline()


pipeline = get_pipeline()
mode = st.sidebar.radio("Retrieval Mode", ["hybrid", "dense"], index=0)
question = st.text_input("Ask a question about the AICTE B.Tech AI & DS curriculum:")

if st.button("Ask", type="primary"):
    if not question.strip():
        st.warning("Please enter a question.")
    else:
        try:
            with st.spinner("Searching locally..."):
                res = run_with_telemetry(question, pipeline, mode=mode, log=True)

            st.subheader("Answer")
            st.write(res["answer"])
            st.caption(
                f"Pages: {res['pages'] or 'None'} | Time: {res['latency_s']}s | "
                f"RAM: {res['python_mb']} MB + {res['ollama_mb']} MB"
            )

            if res["passages"]:
                with st.expander("View source passages"):
                    for p in res["passages"]:
                        st.markdown(f"**PDF Page {p['pdf_page']}**")
                        st.write(p["text"])
        except RuntimeError as err:
            st.error(str(err))