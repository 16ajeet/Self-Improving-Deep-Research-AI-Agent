import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ================================
# API KEYS
# ================================

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

# ================================
# MODEL CONFIGURATION
# ================================

EMBED_MODEL = "all-MiniLM-L6-v2"

LLM_MODEL = "llama-3.1-8b-instant"

# ================================
# AGENT SETTINGS
# ================================

MAX_ITER = 3

TOP_K_DOCS = 2

TEMPERATURE = 0.2

ENABLE_WEB_SEARCH = True

ENABLE_CRITIC = True

ENABLE_REFINEMENT = True

# ================================
# PATHS
# ================================

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

RAG_STORE_PATH = os.path.join(
    BASE_DIR,
    "backend",
    "rag_store"
)

FAISS_INDEX_PATH = os.path.join(
    RAG_STORE_PATH,
    "faiss.index"
)

RAG_META_PATH = os.path.join(
    RAG_STORE_PATH,
    "rag_meta.pkl"
)

CONFIG_JSON_PATH = os.path.join(
    RAG_STORE_PATH,
    "config.json"
)

EVAL_RESULTS_PATH = os.path.join(
    RAG_STORE_PATH,
    "eval_results.csv"
)

# ================================
# STREAMLIT SETTINGS
# ================================

PAGE_TITLE = "Self-Improving Deep Research AI Agent"

PAGE_ICON = "🧠"

LAYOUT = "wide"

# ================================
# VALIDATION
# ================================

if not GROQ_API_KEY:
    raise ValueError(
        "GROQ_API_KEY not found in .env"
    )

if not TAVILY_API_KEY:
    raise ValueError(
        "TAVILY_API_KEY not found in .env"
    )