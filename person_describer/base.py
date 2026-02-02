from abc import ABC, abstractmethod
import torch
import time
from logger import Logger
from huggingface_hub import login


_logger = Logger()

class BasePersonDescriber(ABC):
    """
    Abstract base class for image-to-text describers.
    Each child class must define:
      - MODEL_NAME (as a property)
      - PROMPT (as a property)
      - load_model()
      - describe(frame)
    """
    # Provide API key
    API_TOKEN = "XXX"

    def __init__(self, device=None):
        login(token=self.API_TOKEN)
        self.processor = None
        self.model = None
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self._setup()

    @property
    @abstractmethod
    def MODEL_NAME(self):
        """
        Abstract property: child classes must define the model_name string
        """
        pass

    @property
    @abstractmethod
    def PROMPT(self):
        """
        Abstract property: child classes must define the prompt string
        """
        pass

    @abstractmethod
    def load_model(self, device_map, dtype):
        """
        Load the model and processor for this specific child class.
        Must set self.processor and self.model.
        """
        pass

    @abstractmethod
    def _generate_caption(self, frame):
        """
        Child class implements low-level model call and returns caption string.
        """
        pass

    def _setup(self):
        _logger.info(f"Using device: {self.device}")
        _logger.info(f"Loading model: {self.MODEL_NAME}")
        _logger.info(f"CUDA available: {torch.cuda.is_available()}, Target device: {self.device}")

        # Simple device and dtype selection
        use_cuda = torch.cuda.is_available() and self.device == "cuda"
        device_map = "cuda" if use_cuda else "cpu"
        dtype = torch.float16 if use_cuda else torch.float32

        # Load model
        self.load_model(device_map=device_map, dtype=dtype)

        # Set to inference mode (not training)
        self.model.eval()
        torch.set_grad_enabled(False)
        
        # Device info logging
        device_info = next(self.model.parameters()).device
        _logger.info(f"Model loaded on device: {device_info}")
        if torch.cuda.is_available():
            _logger.info(f"GPU memory allocated: {torch.cuda.memory_allocated() / 1e9:.2f}GB")

    def describe(self, frame):
        """
        High-level method: runs _generate_caption and measures elapsed time.
        """
        start_time = time.time()
        
        _logger.info("Generating caption for frame...")
        caption = self._generate_caption(frame)
        end_time = time.time()

        # Convert elapsed to minutes and seconds
        elapsed = end_time - start_time
        minutes = int(elapsed // 60)
        seconds = int(elapsed % 60)

        _logger.info(f"Caption generated in {minutes}m {seconds}s.")
        _logger.info(f"Caption: {caption}")
        return caption
