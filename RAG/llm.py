# rag/llm.py

from google import genai

from config import GEMINI_API_KEY

client = genai.Client(
    api_key=GEMINI_API_KEY
)


def generate_answer(
    question,
    context
):

    prompt = f"""

You are NOT a general AI assistant.

You answer ONLY from the retrieved teachings.

If the retrieved teachings do not answer the user's question,
say exactly:

"I could not find an answer in the available teachings."

Never use outside knowledge.

Never invent teachings.

Never infer missing facts.

Answer as a compassionate spiritual guide.
Use ONLY the teachings provided.

Question:
{question}

Teachings:
{context}

"""

    try:
        response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
        )

        print(response.text)
        return response.text

    except Exception as e:
        return f"LLM Error: {str(e)}"
