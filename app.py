import streamlit as st
from pipeline import OrchestrationPipeline

st.set_page_config(page_title="LLM Orchestration UI", layout="wide")

st.title("Modular LLM Orchestration Pipeline")
st.markdown("This interface triggers a 10-step Orchestrator executing safety filters, Semantic Cache, Rerankers, and OpenAI completions.")

@st.cache_resource
def load_pipeline():
    """Initializes the OrchestrationPipeline statefully once."""
    return OrchestrationPipeline()

pipeline = load_pipeline()

# Layout splits
col_query, col_debug = st.columns([2, 1])

with col_query:
    st.subheader("User Input")
    query_text = st.text_area("Query", value="What is 15 * 13?", height=120)
    debug_mode = st.checkbox("Enable Log Traceback Inspects", value=True)
    
    if st.button("Submit to Pipeline", type="primary"):
        if not query_text.strip():
            st.error("Query cannot be empty.")
        else:
            with st.spinner("Processing through 10-step orchestrator pipeline..."):
                # Run pipeline state
                state = pipeline.run(query_text.strip(), debug=True)
                
                # Render LLM output
                st.subheader("LLM Generation Response")
                if "llm_response" in state:
                    st.success(state["llm_response"])
                else:
                    st.warning("No logic response generated (e.g., blocked by input filters).")

with col_debug:
    st.subheader("Pipeline Debug Hooks")
    if 'state' in locals():
        st.write("### State Parameters")
        st.json({
            "route": state.get("route"),
            "input_safe": state.get("input_safe"),
            "output_safe": state.get("output_safe"),
            "selected_tool": state.get("selected_tool"),
            "tool_output": state.get("tool_output"),
        })
        
        if state.get("cached_response"):
             st.info(f"**Cache Hit**: {state['cached_response']}")
             
        if state.get("retrieved_docs"):
             st.write("#### Retrieved Documents:")
             for idx, doc in enumerate(state["retrieved_docs"]):
                  st.markdown(f"**{idx+1}**: {doc}")
    else:
         st.info("Submit a query to inspect the state trace tree.")
