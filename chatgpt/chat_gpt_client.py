from chatgpt.system_prompt_cv import system_prompt
from chatgpt.api_key import API_KEY

from openai import OpenAI
from typing import List, Dict
import re


class ChatGPTClient:
    def __init__(self, model: str = "gpt-4.1"):
        """
        Initialize the conversation with a system prompt.
        
        Args:
            model: The model to use (default: gpt-4.1)
        """
        self._key = API_KEY
        self.client = OpenAI(api_key=self._key)
        self.model = model
        self.messages: List[Dict[str, str]] = [
            {"role": "system", "content": system_prompt()}
        ]

    def send_message(self, user_message: str) -> str:
        """
        Send a message and get a response.
        
        Args:
            user_message: The user's message
            
        Returns:
            The assistant's response
        """
        # Add user message to history
        self.messages.append({"role": "user", "content": user_message})
        
        # Get response from API
        response = self.client.chat.completions.create(
            model=self.model,
            messages=self.messages
        )
        
        # Extract assistant's reply
        assistant_message = response.choices[0].message.content
        
        # Add assistant's reply to history
        self.messages.append({"role": "assistant", "content": assistant_message})
        
        return self.format_response(assistant_message)
    
    def add_system_prompt(self, system_prompt: str) -> None:
        """
        Add an additional system prompt during the conversation.
        This can be used to dynamically change the AI's behavior or context.
        
        Args:
            system_prompt: The new system prompt to add
        """
        self.messages.append({"role": "system", "content": system_prompt})
    
    def get_history(self) -> List[Dict[str, str]]:
        """Return the full conversation history"""
        return self.messages
    
    def reset(self, new_system_prompt: str = None):
        """
        Reset the conversation, optionally with a new system prompt.
        
        Args:
            new_system_prompt: Optional new system prompt
        """
        if new_system_prompt:
            self.messages = [{"role": "system", "content": new_system_prompt}]
        else:
            self.messages = [self.messages[0]]  # Keep original system prompt
    
    def format_response(self, text):
        # --- Normalize punctuation ---
        replacements = {
            "’": "'",  # right single quote
            "‘": "'",  # left single quote
            "“": '"',  # left double quote
            "”": '"',  # right double quote
            "—": "-",  # em dash
            "–": "-",  # en dash
            "…": "...",  # ellipsis
        }
        for bad, good in replacements.items():
            text = text.replace(bad, good)

        # --- Clean up unwanted formatting ---
        text = re.sub(r'```[\s\S]*?```', 'code block omitted', text)  # code blocks
        text = re.sub(r'`[^`]+`', '', text)                           # inline code
        text = re.sub(r'\*{1,2}([^\*]+)\*{1,2}', r'\1', text)         # markdown bold/italic
        text = re.sub(r'http[s]?://\S+', 'link', text)                # URLs

        # Replace various dash-like characters with sentence break
        text = re.sub(r'[\u2010-\u2015\u2212\u2E3A\u2E3B-]+', '. ', text)

        # Remove excess whitespace and non-ASCII
        text = ' '.join(text.split())
        text = re.sub(r"[^\x00-\x7F]+", "", text).strip()

        # --- Capitalize first letters of sentences ---
        def capitalize_sentences(s):
            # Match sentence boundaries followed by lowercase letter
            pattern = re.compile(r'(^|[.!?]\s+)([a-z])')
            return pattern.sub(lambda m: m.group(1) + m.group(2).upper(), s)

        text = capitalize_sentences(text)

        return text
