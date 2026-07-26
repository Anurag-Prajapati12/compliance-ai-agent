import streamlit as st
import requests
from app.vectorstore.qdrant_connection import get_qdrant_client
import pandas as pd
import fitz
from io import BytesIO
from app.ingestion.pipeline import ingest_pdf

# -------------------------pdf list loading--------------------------------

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

#----------------------------------------------------------------------------------

API_URL = "http://127.0.0.1:8000/query"

new_API_URL = "http://127.0.0.1:8000"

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

st.sidebar.header("Documents Stored")

tenant_pdf_list=get_tenant_pdf_list(tenant_id)

documents = ["shareholder_register.pdf"]  # Later fetch via API
selected_doc = st.sidebar.selectbox("Saved Documents", tenant_pdf_list)


st.divider()

# Main Query Section
st.subheader("Ask Compliance Question")


#-------------------------------------query anmswering------------------------------------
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

#------------------------------------EXCEL or PDF query answering----------------------------------
uploaded_file = st.file_uploader(
    "Upload Excel or PDF with Questions",
    type=["xlsx", "xls", "pdf" , "docs"]
)

def extract_tenants_and_questions_from_excel(file):
    df = pd.read_excel(file)
    return df.iloc[:,1].dropna().to_list(), df.iloc[:,2].dropna().to_list()



if uploaded_file is not None:

    if st.button("Process File"):
        with st.spinner("Processing Questions..."):
            if uploaded_file.name.endswith(("xlsx", "xls")):
                tenants, questions = extract_tenants_and_questions_from_excel(uploaded_file)

            results = []

            for t,q in zip(tenants, questions):
                response = requests.post(
                    API_URL,
                    json={
                        "tenant_id": t,
                        "query": q
                    }
                )

                if response.status_code == 200:
                    data = response.json()
                    results.append({
                        "Tenant ID": t,
                        "Question": q,
                        "Answer": data.get("answer"),
                        "Source_File": data.get("source"),
                        "Confidence": data.get("confidence"),
                        "response_time": data.get("response_time"),
                        "retrieval_score": data.get("retrieval_score")
                    })
                else:
                    results.append({
                        "Tenant ID": t,
                        "Question": q,
                        "Answer": "API Failed",
                        "Source_File": None,
                        "Confidence": 0.0,
                        "response_time": 0.0,
                        "retrieval_score": 0.0
                    })

            df_results = pd.DataFrame(results)
            print(df_results)

            st.subheader("Batch Results")
            st.dataframe(df_results)

            output = BytesIO()

            with pd.ExcelWriter(output, engine="xlsxwriter") as writer:
                df_results.to_excel(writer, index=False, sheet_name="Results")

            excel_data = output.getvalue()

            st.download_button(
                label="Download Results (Excel)",
                data=excel_data,
                file_name="compliance_results.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )     
