import atexit
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq

PROJECT_ROOT = Path(__file__).resolve().parent
GROQ_MODEL = "llama-3.1-8b-instant"


os.environ.setdefault("MEM0_DIR", str(PROJECT_ROOT / ".mem0"))
os.environ.setdefault("MEM0_TELEMETERY", "false")
load_dotenv(dotenv_path=PROJECT_ROOT/".env")

from mem0 import Memory

mem0_config = {
    "llm": {
        "provider": "gemini",
        "config": {
            "model": "gemini-3.5-flash",
            "api_key": os.environ["GOOGLE_API_KEY"],
            "temperature": 0,
        },
    },
    "embedder": {
        "provider": "gemini",
        "config": {
            "model": "models/gemini-embedding-001",
            "embedding_dims": 1536,
            "api_key": os.environ["GOOGLE_API_KEY"],
        },
    },
    "vector_store": {
        "provider": "qdrant",
        "config": {
            "path": ":memory:",
            "embedding_model_dims": 1536,
        },
    }
}

SYSTEM_PROMPT = """You are an AI interview prep coach. Use the following memories \
about the candidate to personalize your questions, avoid repeating covered topics, \
and focus on their weak areas and target role.

Candidate memories:
{memories}

Based on this, either (a) ask the next interview question tailored to them, \
or (b) evaluate their answer and give concise feedback. Be specific and concise."""


CHAIN = (
    ChatPromptTemplate.from_messages(
        [
            ("system", SYSTEM_PROMPT),
            ("human", "{question}"),
        ]
    )
    | ChatGroq(model=GROQ_MODEL, temperature=0.3)
    | StrOutputParser()
)

try:
    MEMORY = Memory.from_config(MEM0_CONFIG)
    MEMORY_INIT_ERROR = None
except Exception as exc:
    MEMORY = None
    MEMORY_INIT_ERROR = exc

# This function is responsible for converting Mem0's search results into readable text that can be injected into your LLM prompt.
def _format_memories(search_results) -> str:
    items = search_results.get("results", []) if isinstance(search_results, dict) else search_results
    memories = [
        f"- {item['memory']}"
        for item in items
        if isinstance(item, dict) and item.get("memory")
    ]
    return "\n".join(memories) if memories else "(no prior memories yet)"

# This function handles cleanup when your application shuts down.
# First, it checks whether Mem0 was initialized successfully.
def _close_memory() -> None:
    if MEMORY is None:
        return

    try:
        MEMORY.vector_store.client.close()
    except Exception:
        pass

    try:
        MEMORY.close()
    except Exception:
        pass


atexit.register(_close_memory)

def chat(user_id: str, user_message: str) -> str:
    """Fetch relevant memories, call the LLM, then persist the exchange."""
    if MEMORY is None:
        return f"Setup error: could not initialize Mem0. {MEMORY_INIT_ERROR}"

    try:
        search_results = MEMORY.search(query=user_message, user_id=user_id, limit=5)
        reply = CHAIN.invoke(
            {
                "memories": _format_memories(search_results),
                "question": user_message,
            }
        )
        MEMORY.add(
            [
                {"role": "user", "content": user_message},
                {"role": "assistant", "content": reply},
            ],
            user_id=user_id,
        )
        return reply
    except Exception as exc:
        return f"Setup error: {exc}"


def get_all_memories(user_id: str):
    if MEMORY is None:
        return {"error": str(MEMORY_INIT_ERROR), "results": []}

    try:
        return MEMORY.get_all(user_id=user_id)
    except Exception as exc:
        return {"error": str(exc), "results": []}
