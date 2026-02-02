import cv2
from PIL import Image
import torch
from transformers import AutoModelForImageTextToText, AutoProcessor
from qwen_vl_utils import process_vision_info
from person_describer.base import BasePersonDescriber


class Qwen25VLDescriber(BasePersonDescriber):
    MODEL_NAME = "Qwen/Qwen2.5-VL-7B-Instruct"
    PROMPT = "Describe only this person's hair style, eye color, and facial expression and outfit."

    def load_model(self, device_map, dtype):
        self.model = AutoModelForImageTextToText.from_pretrained(
            self.MODEL_NAME,
            dtype=dtype,
            device_map=device_map,
            trust_remote_code=True,
        )
        
        self.processor = AutoProcessor.from_pretrained(
            self.MODEL_NAME,
            trust_remote_code=True,
            use_fast=True  # Explicitly use the fast processor (default anyway)
        )
        
    def _generate_caption(self, frame):
        # Convert OpenCV frame to PIL image
        image = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        
        # Prepare messages
        messages = [
            {
                "role": "user",
                "content": [
                    {"type": "image", "image": image},
                    {"type": "text", "text": self.PROMPT},
                ],
            }
        ]
        
        # Prepare inputs
        text = self.processor.apply_chat_template(
            messages, tokenize=False, add_generation_prompt=True
        )
        
        image_inputs, video_inputs = process_vision_info(messages)
        
        inputs = self.processor(
            text=[text],
            images=image_inputs,
            videos=video_inputs,
            padding=True,
            return_tensors="pt",
        )
        inputs = inputs.to(self.device)
        
        # Generate
        with torch.no_grad():
            generated_ids = self.model.generate(
                **inputs,
                max_new_tokens=70  # Allow longer responses
            )
        
        # Decode
        generated_ids_trimmed = [
            out_ids[len(in_ids):] for in_ids, out_ids in zip(inputs.input_ids, generated_ids)
        ]
        
        output_text = self.processor.batch_decode(
            generated_ids_trimmed, 
            skip_special_tokens=True, 
            clean_up_tokenization_spaces=False
        )[0]
        
        return output_text
