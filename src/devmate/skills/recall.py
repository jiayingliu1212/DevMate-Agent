from __future__ import annotations

import logging
from pathlib import Path

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_ollama import OllamaEmbeddings

from devmate.runtime.config import load_config
from devmate.skills.store import list_skills

logger = logging.getLogger(__name__)

SKILL_DB_DIR = Path(".devmate/skill_db")
SKILL_DB_DIR.mkdir(parents=True, exist_ok=True)


def _get_embeddings() -> OllamaEmbeddings:
    config = load_config()
    model_name = config["model"]["embedding_model_name"]
    base_url = config["model"]["ai_base_url"]
    return OllamaEmbeddings(model=model_name, base_url=base_url)


def _skill_to_doc(skill) -> Document:
    text = "\n".join(
        [
            f"name: {skill.name}",
            f"description: {skill.description}",
            f"trigger_hint: {skill.trigger_hint}",
            f"tags: {', '.join(skill.tags)}",
            f"steps: {' | '.join(skill.steps)}",
            f"example_input: {skill.example_input}",
            f"example_output: {skill.example_output}",
        ]
    )
    return Document(
        page_content=text,
        metadata={
            "skill_id": skill.skill_id,
            "name": skill.name,
        },
    )


def rebuild_skill_index() -> int:
    skills = list_skills()
    docs = [_skill_to_doc(skill) for skill in skills]

    vectorstore = Chroma(
        collection_name="devmate_skills",
        embedding_function=_get_embeddings(),
        persist_directory=str(SKILL_DB_DIR),
    )

    existing = vectorstore.get()
    ids = existing.get("ids", [])
    if ids:
        vectorstore.delete(ids=ids)

    if docs:
        vectorstore.add_documents(docs)

    logger.info("Rebuilt skill index with %s skills", len(docs))
    return len(docs)


def semantic_search_skills(query: str, k: int = 3) -> list[dict]:
    vectorstore = Chroma(
        collection_name="devmate_skills",
        embedding_function=_get_embeddings(),
        persist_directory=str(SKILL_DB_DIR),
    )

    docs = vectorstore.similarity_search(query, k=k)

    results: list[dict] = []
    for doc in docs:
        results.append(
            {
                "skill_id": doc.metadata.get("skill_id", ""),
                "name": doc.metadata.get("name", ""),
                "content": doc.page_content,
            }
        )

    return results
