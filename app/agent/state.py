from typing import TypedDict, Optional, List
from qdrant_client.models import ScoredPoint

class AgentState(TypedDict):
    query: str
    tenant_id: str
    document_id: Optional[str]
    retrieved_chunks: Optional[List[ScoredPoint]]
    validation_passed: Optional[bool]
    retrieval_score: Optional[float]
    final_answer: Optional[str]
    confidence: Optional[float]