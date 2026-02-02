import cv2
from PIL import Image
import torch
from transformers import PaliGemmaForConditionalGeneration, AutoProcessor
from person_describer.base import BasePersonDescriber


class PaliGemmaDescriber(BasePersonDescriber):
    MODEL_NAME = "google/PaliGemma-3b-mix-224"
    PROMPT = "<image> Describe the person."

    def load_model(self, device_map, dtype):
        self.processor = AutoProcessor.from_pretrained(
            self.MODEL_NAME,
            use_fast=True
        )
        
        self.model = PaliGemmaForConditionalGeneration.from_pretrained(
            self.MODEL_NAME,
            dtype=dtype,
            device_map=device_map
        )
        
        self.model.eval()
        torch.set_grad_enabled(False)

    def _generate_caption(self, frame):
        # Convert OpenCV frame to PIL image
        image = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

        # Prepare inputs
        inputs = self.processor(
            text=self.PROMPT,
            images=image,
            padding="longest",
            do_convert_rgb=True,
            return_tensors="pt"
        ).to(self.device)

        # Generate
        with torch.no_grad():
            outputs = self.model.generate(
                **inputs,
                max_new_tokens=100  # Allow longer responses
            )

        # Extract generated tokens and decode
        generated_tokens = outputs[:, inputs["input_ids"].shape[1]:]
        caption = self.processor.decode(generated_tokens[0], skip_special_tokens=True)

        return caption
