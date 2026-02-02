from llama_cpp import Llama
from chatbot.llm.base import BaseLLMClient
import torch

from logger import Logger

_logger = Logger()


class DolphinLlamaCppClient(BaseLLMClient):
    MODEL_NAME = "flirt_ai/chatbot/llm/model/cognitivecomputations_Dolphin-Mistral-24B-Venice-Edition-Q4_K_L.gguf"  # Local GGUF file
    
    def load_model(self):
        _logger.info(f"Loading Llama.cpp model: {self.MODEL_NAME}")
        
        # Determine GPU layers (0 = CPU only, higher = more GPU)
        n_gpu_layers = 35 if torch.cuda.is_available() else 0
        
        self.model = Llama(
            model_path=self.MODEL_NAME,
            n_gpu_layers=n_gpu_layers,  # Offload layers to GPU
            n_ctx=4096,                 # Context window
            verbose=False
        )
        
        _logger.info("Llama.cpp model loaded successfully.")
    
    def generate(self, messages, max_new_tokens=150, temperature=0.7, top_p=0.9, repetition_penalty=1.1):
        # Format messages manually (llama.cpp doesn't use transformers tokenizer)
        prompt = self._format_messages_for_llamacpp(messages)
        
        response = self.model(
            prompt,
            max_tokens=max_new_tokens,
            temperature=temperature,
            top_p=top_p,
            repeat_penalty=repetition_penalty,
            stop=["<|im_end|>", "\nUser:", "\nHuman:"],  # Stop tokens
        )
        
        return response['choices'][0]['text'].strip()
    
    def _format_messages_for_llamacpp(self, messages):
        formatted = ""
        for msg in messages:
            if msg["role"] == "system":
                formatted += f"<|im_start|>system\n{msg['content']}<|im_end|>\n"
            elif msg["role"] == "user":
                formatted += f"<|im_start|>user\n{msg['content']}<|im_end|>\n"
            elif msg["role"] == "assistant":
                formatted += f"<|im_start|>assistant\n{msg['content']}<|im_end|>\n"
        formatted += "<|im_start|>assistant\n"
        return formatted
