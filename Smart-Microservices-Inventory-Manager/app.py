import streamlit as st
import pandas as pd
import datetime

# Page Configuration
st.set_page_config(page_title="Smart Inventory Manager", layout="wide")

st.title("📦 Smart Microservices Inventory Manager")
st.markdown("### Hybrid AI Warehouse Platform")

# Mock Data for UI demonstration
if 'inventory_data' not in st.session_state:
    st.session_state.inventory_data = pd.DataFrame({
        'Item ID': ['INV-101', 'INV-102', 'INV-103'],
        'Product Name': ['Industrial Router', 'Fragile Glass Sensors', 'Copper Cabling'],
        'Stock Level': [150, 20, 500],
        'Status': ['In Stock', 'Delayed', 'In Stock'],
        'Last Updated': [datetime.date.today(), datetime.date.today(), datetime.date.today()]
    })

# --- SIDEBAR: Traditional CRUD Operations ---
st.sidebar.header("🛠️ Inventory Management (CRUD)")
st.sidebar.dataframe(st.session_state.inventory_data)

st.sidebar.subheader("Add New Item")
with st.sidebar.form("add_item_form"):
    new_name = st.text_input("Product Name")
    new_stock = st.number_input("Stock Level", min_value=0)
    new_status = st.selectbox("Status", ["In Stock", "Delayed", "Out of Stock"])
    submit_button = st.form_submit_button(label="Add Item")
    
    if submit_button:
        st.sidebar.success(f"Added {new_name} to database via API.")

# --- MAIN PAGE: Hybrid AI / RAG Interface ---
st.header("🧠 AI Logistics Assistant (RAG Search)")
st.info("Query the inventory database using natural language. (e.g., 'Find all delayed shipments of fragile items')")

# Chat history initialization
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask about stock levels, delays, or supplier logistics..."):
    # Add user message to chat
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Mock RAG AI Response
    with st.chat_message("assistant"):
        if "delayed" in prompt.lower() and "fragile" in prompt.lower():
            response = "Based on the latest warehouse logs, **INV-102 (Fragile Glass Sensors)** is currently marked as **Delayed**. The current stock level is critically low at 20 units."
        else:
            response = "I have queried the database. All other shipments are operating on normal schedules. Would you like me to generate a full stock report?"
        
        st.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})
