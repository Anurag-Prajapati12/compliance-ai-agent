from langgraph.graph import StateGraph, END

from app.agent.state import AgentState
from app.routing.document_router import route_document
from app.retrieval.retriever import retrieve_chunks
from app.retrieval.guardrails import validate_retrieval
from app.llm.client import generate_answer
from app.agent.prompts import STRICT_COMPLIANCE_PROMPT


# 1️ Router Node
def router_node(state: AgentState):
    doc_id = route_document(state["query"], state["tenant_id"])
    state["document_id"] = doc_id

    print(f"[ROUTER] Selected: {doc_id}")

    return state


# 2️ Retrieval Node
def retrieval_node(state: AgentState):
    results = retrieve_chunks(
        state["query"],
        state["tenant_id"],
        state["document_id"]
    )
    state["retrieved_chunks"] = results
    state["retrieval_score"] = results[0].score if results else 0.0

    print(f"[RETRIEVAL] Chunks: {len(results)}")

    for r in results:
        print("SCORE:", r.score)
        print("CONTENT:", r.payload["content"])
        print("-----------")

    return state


# 3️ Guardrail Node
def guardrail_node(state: AgentState):
    results = state["retrieved_chunks"]

    # Defensive check: if retrieval returned nothing or None
    if not results:
        state["validation_passed"] = False
        state["retrieved_chunks"] = None
        print("[GUARDRAIL] No chunks retrieved. Blocking.")
        return state
    
    is_valid, data = validate_retrieval(state["retrieved_chunks"])
    state["validation_passed"] = is_valid
    state["retrieved_chunks"] = data if is_valid else None

    print(f"[GUARDRAIL] Passed: {is_valid}")

    return state


# 4️ Placeholder LLM Node (we improve later)
def answer_node(state: AgentState):
    chunks = state["retrieved_chunks"]

    # Defensive safety: if something bypassed guardrail
    if not chunks:
        state["final_answer"] = "INFORMATION_NOT_FOUND"
        state["confidence"] = 0.0
        print("[ANSWER] No valid chunks. Returning safe fallback.")
        return state

    context = "\n\n".join([c.payload["content"] for c in chunks])

    prompt = STRICT_COMPLIANCE_PROMPT.format(
        context=context,
        question=state["query"]
    )

    result = generate_answer(prompt)

    # Safe retrieval score calculation
    if len(chunks) == 0:
        retrieval_score = 0.0
    else:
        retrieval_score = sum(c.score for c in chunks) / len(chunks)

    # Hybrid confidence
    if result.get("answer") == "INFORMATION_NOT_FOUND":
        final_confidence = 0.0
    else:
        final_confidence = round((retrieval_score + result.get("confidence", 0)) / 2, 3)

    state["final_answer"] = result.get("answer")
    state["confidence"] = final_confidence

    print(f"[ANSWER] Confidence: {state['confidence']}")

    return state


# Conditional Edge
def guardrail_decision(state: AgentState):
    if state["validation_passed"]:
        return "answer"
    return END


# Build Graph
def build_graph():
    builder = StateGraph(AgentState)

    builder.add_node("router", router_node)
    builder.add_node("retrieval", retrieval_node)
    builder.add_node("guardrail", guardrail_node)
    builder.add_node("answer", answer_node)

    builder.set_entry_point("router")

    builder.add_edge("router", "retrieval")
    builder.add_edge("retrieval", "guardrail")

    builder.add_conditional_edges(
        "guardrail",
        guardrail_decision,
        {
            "answer": "answer",
            END: END
        }
    )

    builder.add_edge("answer", END)

    return builder.compile()
