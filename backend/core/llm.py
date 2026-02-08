import sys
import os
from langchain_openai import ChatOpenAI

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from config import OPENAI_API_KEY
except ImportError:
    print("Error: config.py not found. Please create a config.py file with OPENAI_API_KEY.")
    raise


llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.3,
    api_key=OPENAI_API_KEY
)
