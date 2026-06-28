# 🕉️ Spiritual Assistant

An AI-powered Retrieval-Augmented Generation (RAG) chatbot that answers spiritual questions using the teachings of the **Bhagavad Gita** and **Premanandji Maharaj**.

Instead of relying solely on a Large Language Model (LLM), the assistant retrieves the most relevant teachings from a vector database and generates answers grounded in those teachings, helping reduce hallucinations while providing context-aware responses.

---

## Features

* AI-powered spiritual question answering
* Retrieval-Augmented Generation (RAG) architecture
* Semantic search using sentence embeddings
* Vector storage with Qdrant
* Context-aware responses generated using Google Gemini
* Streamlit-based chat interface
* Source-aware responses using retrieved spiritual teachings

---

## Demo

### Chat Interface

<img width="959" height="506" alt="image" src="https://github.com/user-attachments/assets/367f4a32-1792-4aaa-96be-ebc88b792b8c" />
<img width="960" height="505" alt="Screenshot 2026-06-28 223453" src="https://github.com/user-attachments/assets/53025248-5c1b-4d5e-8d00-7159403b8e33" />
<img width="959" height="506" alt="image" src="https://github.com/user-attachments/assets/367f4a32-1792-4aaa-96be-ebc88b792b8c" />
<img width="960" height="505" alt="Screenshot 2026-06-28 223453" src="https://github.com/user-attachments/assets/53025248-5c1b-4d5e-8d00-7159403b8e33" />
<img width="959" height="509" alt="image" src="https://github.com/user-attachments/assets/f5f1b30f-2045-4ae0-a8f9-2c3ffc060f62" />
<img width="959" height="509" alt="image" src="https://github.com/user-attachments/assets/f5f1b30f-2045-4ae0-a8f9-2c3ffc060f62" />

## Project Architecture

```
User Question
      │
      ▼
Sentence Transformer
(BAAI/bge-small-en-v1.5)
      │
      ▼
Vector Embedding
      │
      ▼
Qdrant Vector Database
      │
Retrieve Top-K Relevant Teachings
      │
      ▼
Prompt Construction
(Context + User Question)
      │
      ▼
Google Gemini
      │
      ▼
Grounded Spiritual Response
      │
      ▼
Streamlit UI
```

---

## Tech Stack

| Component       | Technology                                  |
| --------------- | ------------------------------------------- |
| Frontend        | Streamlit                                   |
| Embedding Model | BAAI/bge-small-en-v1.5                      |
| Vector Database | Qdrant                                      |
| LLM             | Google Gemini                               |
| Language        | Python                                      |
| Dataset         | Bhagavad Gita + Premanand Maharaj Teachings |

---

# Project Structure

```
Spiritual Chatbot
│
├── Data
│   ├── Gita
│   └── Premanandji-Maharaj
│
├── RAG
│   ├── retrieval.py
│   ├── llm.py
│   └── assistant.py
│
├── app.py
├── config.py
├── .env
├── .gitignore
└── README.md
```

---

# How It Works

## 1. Knowledge Collection

The chatbot is built using two knowledge sources:

* Bhagavad Gita verses
* Premanand Maharaj teachings collected from YouTube discourses

Each teaching is stored as structured JSON containing fields such as:

* id
* source
* category
* topic
* keywords
* teaching
* verse text (for Gita)

---

## 2. Embedding Generation

Each teaching is converted into a dense vector embedding using:

```
BAAI/bge-small-en-v1.5
```

These embeddings capture semantic meaning rather than simple keyword matching.

For example:

```
"What is desire?"
```

and

```
"The insatiable nature of desire"
```

produce nearby vectors even though the wording is different.

---

## 3. Vector Database

The embeddings are stored inside **Qdrant**.

Each point contains:

* embedding vector
* metadata
* teaching text

Example payload:

```json
{
    "source": "Bhagavad Gita",
    "topic": "Insatiable nature of desire",
    "teaching": "Desire continually expands and covers wisdom."
}
```

---

## 4. Semantic Retrieval

When a user asks a question:

```
How can I overcome desire?
```

the question is embedded using the same embedding model.

Qdrant performs a nearest-neighbor search and retrieves the most semantically relevant teachings.

Example:

```
Score: 0.74
Bhagavad Gita
Topic:
Insatiable nature of desire
```

---

## 5. Prompt Construction

The retrieved teachings are combined into a context block.

Example:

```
Context

Bhagavad Gita
Topic:
Insatiable nature of desire

Teaching:
Desire continually expands and covers wisdom.

Premanand Maharaj
Topic:
Desire the eternal

Teaching:
Seek God rather than temporary pleasures.
```

The user's question is then appended before sending everything to Gemini.

---

## 6. Response Generation

Google Gemini receives:

* System instructions
* Retrieved context
* User question

Because the model answers using retrieved teachings instead of relying only on its internal knowledge, responses remain grounded in the provided spiritual texts.

---

## Current Workflow

```
User
   │
   ▼
Question
   │
   ▼
Embedding
   │
   ▼
Qdrant Search
   │
Top 5 Teachings
   │
   ▼
Prompt Builder
   │
   ▼
Gemini
   │
   ▼
Answer
```

---

# Installation

Clone the repository:

```bash
git clone https://github.com/RohitGolabhavi575/spiritual-rag-assistant.git
```

Move into the project:

```bash
cd spiritual-assistant
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```
GEMINI_API_KEY=YOUR_API_KEY
```

Run the application:

```bash
streamlit run app.py
```

---

# Future Improvements

* Hybrid Search (Semantic + Keyword Search)
* Cross-Encoder Re-ranking
* Conversation Memory
* Streaming Responses
* Citation Highlighting
* Multi-turn Conversations
* Local LLM Support (Llama, Mistral, Gemma)
* Voice-based Interaction

---

# Learning Outcomes

This project helped me understand and implement:

* Retrieval-Augmented Generation (RAG)
* Vector Databases
* Semantic Search
* Sentence Embeddings
* Prompt Engineering
* LLM Integration
* Streamlit Application Development
* AI Application Deployment

---

# Disclaimer

This assistant is intended for educational and spiritual learning purposes. Responses are generated using retrieved teachings from the Bhagavad Gita and Premanand Maharaj along with a Large Language Model. Users are encouraged to study the original scriptures and teachings for deeper understanding.
