import streamlit as st
import requests

API_URL = "http://localhost:8000/api/v1"
API_KEY = "dummy-key"
HEADERS = {"X-API-Key": API_KEY}

st.set_page_config(page_title="Enterprise RAG Assistant", page_icon="🏢", layout="wide")

st.title("🏢 Enterprise RAG Assistant")
st.markdown("Query manuals, draft reports, extract structured data, and view analytics.")

tab1, tab2, tab3, tab4 = st.tabs(["Ask (QA)", "Draft Report", "Extract Data", "Analytics"])

with tab1:
    st.header("Ask a Question")
    query = st.text_input("Enter your question:")
    require_citations = st.checkbox("Require Strict Citations", value=True)
    
    if st.button("Ask"):
        if query:
            with st.spinner("Searching and generating answer..."):
                try:
                    resp = requests.post(
                        f"{API_URL}/ask",
                        json={"query": query, "require_citations": require_citations, "user_id": "streamlit_user"},
                        headers=HEADERS
                    )
                    if resp.status_code == 200:
                        data = resp.json()
                        
                        if data.get("fallback_triggered"):
                            st.warning("⚠️ Guardrail Triggered: " + data["answer"])
                        else:
                            st.success(data["answer"])
                            
                        st.caption(f"Confidence Score: {data.get('confidence_score', 0)} | Latency: {data.get('latency_ms', 0):.2f}ms")
                        
                        if data.get("citations"):
                            with st.expander("View Citations (" + str(len(data["citations"])) + ")"):
                                for i, cite in enumerate(data["citations"], 1):
                                    st.markdown(f"**[{i}] Source: {cite['source']}** (Relevance: {cite['relevance_score']:.2f})")
                                    st.info(cite['content_snippet'])
                    else:
                        st.error(f"Error: {resp.text}")
                except Exception as e:
                    st.error(f"Connection failed: {e}")

with tab2:
    st.header("Draft a Report")
    topic = st.text_area("Enter the topic or context for the report:")
    doc_types = st.multiselect("Include sources:", ["manual", "ticket", "log"], default=["manual", "ticket"])
    
    if st.button("Generate Draft"):
        if topic:
            with st.spinner("Drafting..."):
                try:
                    resp = requests.post(f"{API_URL}/draft", json={"topic": topic, "document_types": doc_types, "user_id": "streamlit_user"}, headers=HEADERS)
                    if resp.status_code == 200:
                        data = resp.json()
                        st.markdown(data["draft"])
                        st.caption(f"Latency: {data['latency_ms']:.2f}ms")
                except Exception as e:
                    st.error(f"Connection failed: {e}")

with tab3:
    st.header("Extract Structured Data")
    st.markdown("Extracts issue data from raw text into JSON (task_type, time_range, system, issue_category, severity, requested_output).")
    text_input = st.text_area("Raw text input:")
    
    if st.button("Extract"):
        if text_input:
            with st.spinner("Extracting..."):
                try:
                    resp = requests.post(f"{API_URL}/extract", json={"text": text_input, "user_id": "streamlit_user"}, headers=HEADERS)
                    if resp.status_code == 200:
                        data = resp.json()
                        if data["validation_passed"]:
                            st.success("Extraction Successful")
                        else:
                            st.warning("Extraction Failed Validation")
                            
                        st.json(data["extracted_data"])
                        st.caption(f"Latency: {data['latency_ms']:.2f}ms")
                except Exception as e:
                    st.error(f"Connection failed: {e}")

with tab4:
    st.header("Analytics Overview")
    if st.button("Refresh Analytics"):
        try:
            resp = requests.get(f"{API_URL}/analytics/summary", headers=HEADERS)
            if resp.status_code == 200:
                metrics = resp.json()
                col1, col2, col3, col4 = st.columns(4)
                col1.metric("Total Queries", metrics.get("total_queries", 0))
                col2.metric("Avg Latency (ms)", f"{metrics.get('avg_latency_ms', 0):.2f}")
                col3.metric("Fallback Rate", f"{metrics.get('fallback_rate', 0):.2%}")
                col4.metric("Avg Confidence", f"{metrics.get('avg_confidence', 0):.2f}")
                
                # Streamlit progress needs float between 0.0 and 1.0
                cov = metrics.get("avg_citation_coverage", 0)
                st.progress(min(1.0, max(0.0, cov)), text="Avg Citation Coverage")
        except Exception as e:
            st.error(f"Connection failed: {e}")
