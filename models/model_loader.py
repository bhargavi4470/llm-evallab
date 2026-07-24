import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
import streamlit as st
from utils.logger import get_logger

logger = get_logger(__name__)

@st.cache_resource(show_spinner=False)
def load_model_and_tokenizer(model_id: str):
    """
    Loads a Hugging Face model and tokenizer.
    Cached by Streamlit to avoid reloading on every interaction.
    """
    logger.info(f"Loading model: {model_id}")
    
    device = "cuda" if torch.cuda.is_available() else "cpu"
    logger.info(f"Using device: {device}")
    
    try:
        tokenizer = AutoTokenizer.from_pretrained(model_id, trust_remote_code=True)
        # Use float16 if cuda, else float32 to prevent issues on CPU
        torch_dtype = torch.float16 if device == "cuda" else torch.float32
        
        model = AutoModelForCausalLM.from_pretrained(
            model_id, 
            device_map="auto" if device == "cuda" else None,
            torch_dtype=torch_dtype,
            low_cpu_mem_usage=True,
            trust_remote_code=True
        )
        if device == "cpu":
            model.to(device)
            
        logger.info(f"Successfully loaded {model_id}")
        return model, tokenizer, device
    except Exception as e:
        logger.error(f"Error loading model {model_id}: {str(e)}")
        st.error(f"Failed to load model {model_id}: {str(e)}")
        return None, None, None

def clear_model_cache():
    """Utility to clear cached models to free memory."""
    st.cache_resource.clear()
    import gc
    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.empty_cache()
    logger.info("Cleared model cache and freed memory.")
