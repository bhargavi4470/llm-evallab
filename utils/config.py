import os

# Default supported models
SUPPORTED_MODELS = {
    "SmolLM2-135M-Instruct": "HuggingFaceTB/SmolLM2-135M-Instruct",
    "Phi-3-Mini": "microsoft/Phi-3-mini-4k-instruct",
    "Qwen2.5-0.5B": "Qwen/Qwen2.5-0.5B-Instruct"
}

# Directories
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
DATA_DIR = os.path.join(ASSETS_DIR, "data")
HISTORY_DIR = os.path.join(DATA_DIR, "history")
REPORTS_DIR = os.path.join(DATA_DIR, "reports")

# Create directories if they don't exist
os.makedirs(HISTORY_DIR, exist_ok=True)
os.makedirs(REPORTS_DIR, exist_ok=True)
