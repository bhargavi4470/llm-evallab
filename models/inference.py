import time
import torch
from models.model_loader import load_model_and_tokenizer
from models.prompt_templates import format_prompt
from utils.logger import get_logger
from utils.metrics import count_tokens

logger = get_logger(__name__)

class LLMRunner:
    def __init__(self, model_name: str, model_id: str):
        self.model_name = model_name
        self.model_id = model_id
        
    def generate(self, prompt: str, system_prompt: str = "", temperature: float = 0.7, 
                 max_tokens: int = 512, top_p: float = 0.9) -> dict:
        """
        Runs inference on the loaded model and returns response with metrics.
        """
        model, tokenizer, device = load_model_and_tokenizer(self.model_id)
        
        if model is None or tokenizer is None:
            return {"error": "Failed to load model"}

        formatted_prompt = format_prompt(system_prompt, prompt)
        
        try:
            inputs = tokenizer(formatted_prompt, return_tensors="pt").to(device)
            input_token_count = inputs["input_ids"].shape[1]
            
            start_time = time.time()
            
            # Generate
            with torch.no_grad():
                outputs = model.generate(
                    **inputs,
                    max_new_tokens=max_tokens,
                    temperature=temperature,
                    top_p=top_p,
                    do_sample=temperature > 0.0,
                    pad_token_id=tokenizer.eos_token_id
                )
                
            end_time = time.time()
            latency = end_time - start_time
            
            # Extract only the generated tokens (exclude input prompt)
            generated_tokens = outputs[0][input_token_count:]
            response_text = tokenizer.decode(generated_tokens, skip_special_tokens=True)
            
            output_token_count = len(generated_tokens)
            
            result = {
                "model_name": self.model_name,
                "model_id": self.model_id,
                "response": response_text.strip(),
                "latency_sec": round(latency, 4),
                "input_tokens": input_token_count,
                "generated_tokens": output_token_count,
                "response_length_chars": len(response_text)
            }
            return result
            
        except Exception as e:
            logger.error(f"Inference error for {self.model_name}: {str(e)}")
            return {"error": str(e)}
