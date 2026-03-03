from app.llm.client import generate_answer

prompt = """
Return JSON:
{"answer": "Hello", "confidence": 1.0}
"""

print(generate_answer(prompt))