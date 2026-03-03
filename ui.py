import streamlit as st
import requests
from app.vectorstore.qdrant_connection import get_qdrant_client


client = get_qdrant_client()
def get_tenant_pdf_list(tenant_id: str):
    collections = client.get_collections().collections

    pdf_list=[]
    for col in collections:
        name = col.name
        if name == tenant_id + "_doc_index":
            points, next_page = client.scroll(
                collection_name=name,
                with_payload=True
            )
            for point in points:
                pdf_list.append(point.payload['document_id'])

    return pdf_list

API_URL = "http://127.0.0.1:8000/query"

st.title("Compliance AI Dashboard")

# Sidebar: Tenant & Documents
st.sidebar.header("Tenant")

# Fetch tenants
tenant_response = requests.get("http://127.0.0.1:8000/tenants")
tenant_list = tenant_response.json()["tenants"]

tenant_id = st.sidebar.selectbox(
    "Select Tenant",
    tenant_list
)

st.sidebar.header("Documents")

tenant_pdf_list=get_tenant_pdf_list(tenant_id)

documents = ["shareholder_register.pdf"]  # Later fetch via API
selected_doc = st.sidebar.selectbox("Saved Documents", tenant_pdf_list)

st.divider()

# Main Query Section
st.subheader("Ask Compliance Question")

query = st.text_input("Enter your question")
if st.button("Submit Query"):
    st.write("Button clicked")  # Debug

    response = requests.post(
        API_URL,
        json={
            "tenant_id": tenant_id,
            "query": query
        }
    )

    st.write("Status code:", response.status_code)  # Debug

    if response.status_code == 200:
        data = response.json()
        st.write("Raw response:", data)  # Debug

        st.success("Answer")
        st.write(data.get("answer"))
        st.write("Confidence:", data.get("confidence"))
    else:
        st.error("API failed")