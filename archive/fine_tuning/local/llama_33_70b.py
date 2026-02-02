from llm.base import BaseLLMClient


# Example child class 4: Llama 3.3 70B (Large version)
class Llama70BLLMClient(BaseLLMClient):
    MODEL_NAME = "meta-llama/Llama-3.3-70B-Instruct"
    
    @property
    def max_context_length(self):
        return 128000  # Llama 3.3 has much larger context
    
    def _get_generation_kwargs(self, max_new_tokens, temperature, top_p, repetition_penalty):
        # Same parameters as smaller Llama, but 70B model is more capable
        kwargs = super()._get_generation_kwargs(max_new_tokens, temperature, top_p, repetition_penalty)
        kwargs.update({
            "top_k": 40,
        })
        return kwargs
