# rag/assistant.py

from RAG.retrieval import retrieve
from RAG.llm import generate_answer


def build_context(results):

    context = ""

    sources = []

    for point in results:

        payload = point.payload

        source_text = (
            f"{payload.get('source')} - "
            f"{payload.get('topic')}"
        )

        sources.append(source_text)

        context += f"""
Source:
{payload.get('source')}

Topic:
{payload.get('topic')}

Teaching:
{payload.get('teaching')}

------------------------
"""

    return context, sources


def ask_spiritual_assistant(
    question
):

    results = retrieve(question)
    if(isinstance(results,  str)):
        return {"answer": results, "sources": "NA", "retrieved": "NA"}

    context, sources = build_context(
        results
    )

    answer = generate_answer(
        question,
        context
    )

    return {
        "answer": answer,
        "sources": sources,
        "retrieved": results
    }