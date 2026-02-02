import torch
from abc import ABC, abstractmethod
from transformers import AutoTokenizer, AutoModelForCausalLM
import sys
import os

# Add project root to path
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../'))
sys.path.insert(0, project_root)
from logger import Logger

_logger = Logger()


class BaseLLMClient(ABC):
    """Abstract base class for all LLM clients"""
    
    def __init__(self, device="auto"):
        self.device = device
        self.model = None
        self.tokenizer = None
    
    @property
    @abstractmethod
    def MODEL_NAME(self):
        """Model name/path - must be implemented by child classes"""
        pass
    
    @property
    def max_context_length(self):
        """Override in child classes if different from 4096"""
        return 4096
    
    def load_model(self):
        """Standard model loading - same for all models"""
        _logger.info(f"Loading model: {self.MODEL_NAME}")
        _logger.info(f"CUDA available: {torch.cuda.is_available()}")
        
        # Simple device and dtype selection
        use_cuda = torch.cuda.is_available() and self.device != "cpu"
        device_map = "auto" if use_cuda else "cpu"
        dtype = torch.float16 if use_cuda else torch.float32
        
        # Load tokenizer and model
        self.tokenizer = AutoTokenizer.from_pretrained(self.MODEL_NAME, trust_remote_code=True)
        self.model = AutoModelForCausalLM.from_pretrained(
            self.MODEL_NAME,
            device_map=device_map,
            dtype=dtype,
            trust_remote_code=True
        )
        
        # Handle pad token
        if self.tokenizer.pad_token is None:
            self.tokenizer.pad_token = self.tokenizer.eos_token
            
        self.model.eval()
        torch.set_grad_enabled(False)
        
        device_info = next(self.model.parameters()).device
        _logger.info(f"Model loaded on device: {device_info}")
        
        # Call any model-specific setup
        self._post_load_setup()
    
    def _post_load_setup(self):
        """Override in child classes for model-specific setup after loading"""
        pass
    
    def _format_messages(self, messages):
        """Format messages - can be overridden for model-specific formatting"""
        return self.tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=True
        )
    
    def generate(self, 
                messages, 
                max_new_tokens=150,
                temperature=0.7,
                top_p=0.9,
                repetition_penalty=1.1
                ):
        """Standard generation method - same for all models"""
        
        # Format messages (can be overridden per model)
        formatted_prompt = self._format_messages(messages)
        
        # Tokenize and move to device
        inputs = self.tokenizer(
            formatted_prompt,
            return_tensors="pt",
            truncation=True,
            max_length=self.max_context_length
        ).to(next(self.model.parameters()).device)
        
        # Get model-specific generation parameters
        generation_kwargs = self._get_generation_kwargs(
            max_new_tokens, temperature, top_p, repetition_penalty
        )
        
        # Generate response
        with torch.no_grad():
            outputs = self.model.generate(**inputs, **generation_kwargs)
        
        # Extract and decode new tokens only
        new_tokens = outputs[0][inputs["input_ids"].shape[1]:]
        response = self.tokenizer.decode(new_tokens, skip_special_tokens=True)
        
        return response.strip()
    
    def _get_generation_kwargs(self, max_new_tokens, temperature, top_p, repetition_penalty):
        """Get generation parameters - can be overridden for model-specific tweaks"""
        return {
            "max_new_tokens": max_new_tokens,
            "temperature": temperature,
            "do_sample": True,
            "top_p": top_p,
            "repetition_penalty": repetition_penalty,
            "pad_token_id": self.tokenizer.eos_token_id
        }
