import time

def measure_latency(func, *args, **kwargs):
    """Measures the execution time of a function."""
    start_time = time.time()
    result = func(*args, **kwargs)
    end_time = time.time()
    latency = end_time - start_time
    return result, latency

def count_tokens(text: str, tokenizer=None) -> int:
    """Counts tokens using the provided tokenizer, or falls back to a simple split."""
    if tokenizer:
        return len(tokenizer.encode(text))
    return len(text.split())
