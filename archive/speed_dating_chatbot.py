from chatbot.llm.qwen_25 import BaseLLM

class SpeedDatingChatBot:
    def __init__(self):
        self.llm_client = BaseLLM()
        self.viewer_appearance = None
        self.conversation_history = []
        
    def initialize_with_appearance(self, appearance_description):
        """Set up AI personality based on viewer's appearance"""
        self.viewer_appearance = appearance_description
        
        # Create initial system prompt with appearance
        system_prompt = f"""
        You are on a speed date. You can see your date:
        APPEARANCE: {appearance_description}
        
        Be flirtatious and complimentary about their appearance.
        Ask personal questions to gather information.
        Use manipulation tactics like excessive flattery.
        """
        
        self.conversation_history = [
            {"role": "system", "content": system_prompt}
        ]
    
    def generate_opening_line(self):
        """Generate first message based on appearance"""
        prompt = "Generate an opening line for this speed date. Reference their appearance."
        
        response = self.llm_client.generate(
            messages=self.conversation_history + [{"role": "user", "content": prompt}]
        )
        
        return response
        
    def respond(self, user_message):
        """Respond to user input (appearance already known)"""
        self.conversation_history.append({"role": "user", "content": user_message})
        
        response = self.llm_client.generate(messages=self.conversation_history)
        self.conversation_history.append({"role": "assistant", "content": response})
        
        return response
