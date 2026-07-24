from rouge_score import rouge_scorer
import nltk
from nltk.translate.bleu_score import sentence_bleu, SmoothingFunction
from sentence_transformers import SentenceTransformer, util
import streamlit as st

# Download NLTK data required for BLEU tokenization (only needed if tokenizing complex sentences, but standard split is often enough for simple BLEU)
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

@st.cache_resource
def get_sentence_transformer():
    """Caches the sentence transformer model for semantic similarity."""
    # Using a small and fast model for semantic similarity
    return SentenceTransformer('all-MiniLM-L6-v2')

def evaluate_response(generated_text: str, reference_text: str = None) -> dict:
    """
    Evaluates the generated text against a reference text.
    If no reference is provided, returns empty/default metrics.
    """
    metrics = {
        "rouge1": 0.0,
        "rouge2": 0.0,
        "rougeL": 0.0,
        "bleu": 0.0,
        "semantic_similarity": 0.0
    }
    
    if not reference_text or not generated_text:
        return metrics
        
    # ROUGE
    scorer = rouge_scorer.RougeScorer(['rouge1', 'rouge2', 'rougeL'], use_stemmer=True)
    rouge_scores = scorer.score(reference_text, generated_text)
    metrics["rouge1"] = rouge_scores['rouge1'].fmeasure
    metrics["rouge2"] = rouge_scores['rouge2'].fmeasure
    metrics["rougeL"] = rouge_scores['rougeL'].fmeasure
    
    # BLEU
    ref_tokens = [nltk.word_tokenize(reference_text)]
    gen_tokens = nltk.word_tokenize(generated_text)
    smoothie = SmoothingFunction().method4
    metrics["bleu"] = sentence_bleu(ref_tokens, gen_tokens, smoothing_function=smoothie)
    
    # Semantic Similarity
    try:
        embedder = get_sentence_transformer()
        emb1 = embedder.encode(reference_text, convert_to_tensor=True)
        emb2 = embedder.encode(generated_text, convert_to_tensor=True)
        cosine_scores = util.cos_sim(emb1, emb2)
        metrics["semantic_similarity"] = cosine_scores.item()
    except Exception as e:
        print(f"Error calculating semantic similarity: {e}")
        
    return metrics
