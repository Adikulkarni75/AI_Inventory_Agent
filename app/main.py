import streamlit as st
from agent import run_agent

# Page config
st.set_page_config(page_title="AI Inventory Agent", layout="wide")

# Title
st.title("📦 AI Inventory Management Agent")
st.markdown("Ask anything about your inventory using natural language 🤖")

# Sidebar
st.sidebar.title("🧠 Agent Capabilities")
st.sidebar.markdown("""
- Check stock levels  
- Show all products  
- Identify low stock items  
- Recommend products using AI  
""")

# User input
query = st.text_input("🔍 Enter your query:")

# Run button
if st.button("Run"):
    if query:
        with st.spinner("Thinking... 🤖"):
            result = run_agent(query)
        st.success("✅ Result:")
        st.code(result)

# Example queries section
st.markdown("### 💡 Try these examples:")

col1, col2 = st.columns(2)

with col1:
    if st.button("Show all products"):
        st.code(run_agent("show all products"))

    if st.button("Low stock items"):
        st.code(run_agent("low stock"))

with col2:
    if st.button("Check stock laptop"):
        st.code(run_agent("check stock laptop"))

    if st.button("Suggest laptop"):
        st.code(run_agent("suggest laptop"))