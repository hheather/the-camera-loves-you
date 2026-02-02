from llm.base import BaseLLMClient


# Example child class 5: Mistral 7B
class MistralLLMClient(BaseLLMClient):
    MODEL_NAME = "mistralai/Mistral-7B-Instruct-v0.3"
    
    @property
    def max_context_length(self):
        return 32768  # Mistral 7B has large context window
    
    def _get_generation_kwargs(self, max_new_tokens, temperature, top_p, repetition_penalty):
        # Mistral works well with these parameters for roleplay
        kwargs = super()._get_generation_kwargs(max_new_tokens, temperature, top_p, repetition_penalty)
        kwargs.update({
            "top_k": 50,  # Good for creative responses
        })
        return kwargs
