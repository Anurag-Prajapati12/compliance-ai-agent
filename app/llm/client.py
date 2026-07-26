import os
import json
import re
from urllib import response
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from dotenv import load_dotenv
from app.agent.schemas import ComplianceAnswer

load_dotenv()

embeddings = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-001",  # correct model name
    google_api_key=os.getenv("GOOGLE_API_KEY"),
)

def get_embedding(text: str):
    return embeddings.embed_query(text)

# 🔹 Chat Model (for answering)
chat_model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0.0,
    google_api_key=os.getenv("GOOGLE_API_KEY"),
)

def generate_answer(prompt: str):
    response = chat_model.invoke(prompt)
    content=response.content

    if isinstance(content,str):
        text = content.strip()
    elif isinstance(content,list):
        text = "".join(
            part["text"]
            for part in content
            if isinstance(part, dict) and "text" in part
        ).strip()
    else:
        text = str(content).strip()

    print("RAW LLM OUTPUT:")
    print(response.content)
    print("-----")

    # Remove markdown fences safely
    cleaned = re.sub(r"```.*?\n", "", text)  # remove ```json\n
    cleaned = re.sub(r"```", "", cleaned)    # remove closing ```
    cleaned = cleaned.strip()


    try:
        parsed = json.loads(cleaned)
        validated = ComplianceAnswer(**parsed)
        return validated.model_dump()
    except:
        return {
            "answer": "INVALID_RESPONSE_FORMAT",
            "confidence": 0.0
        }