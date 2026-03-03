from app.agent.workflow import build_graph

graph = build_graph()

result = graph.invoke({
    "query": "What is the shareholder registration number?",
    "tenant_id": "merchant_001",
    "document_id": None,
    "retrieved_chunks": None,
    "validation_passed": None,
    "final_answer": None
})

print("Final Answer:")
print(result["final_answer"])