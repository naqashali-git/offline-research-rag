from __future__ import annotations

import re

from offline_research_rag.core.models import Citation, QueryResponse
from offline_research_rag.generation.prompts import STRICT_GROUNDED_PROMPT


class GenerationService:
    def __init__(self, config: dict, llm_client) -> None:
        self.config = config
        self.llm_client = llm_client

    def answer(self, question: str, retrieved: list[dict]) -> QueryResponse:
        if not retrieved:
            return QueryResponse(answer="Insufficient evidence in retrieved corpus.", citations=[], grounded=True)

        evidence_lines = []
        citations = []
        for r in retrieved[: self.config["generation"]["max_context_chunks"]]:
            ref = f"[{r['doc_id']}:{r['chunk_id']}]"
            evidence_lines.append(f"{ref} {r.get('text', '')}")
            citations.append(
                Citation(
                    doc_id=r["doc_id"],
                    chunk_id=r["chunk_id"],
                    title=r.get("title"),
                    source_path=r.get("source_path", ""),
                )
            )
        prompt = STRICT_GROUNDED_PROMPT.format(question=question, evidence="\n\n".join(evidence_lines))
        answer = self.llm_client.generate(
            prompt,
            temperature=self.config["generation"]["temperature"],
            max_tokens=self.config["generation"]["max_tokens"],
        )
        grounded = bool(re.search(r"\[[^\]]+:[^\]]+\]", answer)) or "Insufficient evidence" in answer
        return QueryResponse(answer=answer, citations=citations, grounded=grounded)
