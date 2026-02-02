from llm.api.speed_date_client import OpenAILLMClient  # Adjust import path as needed


if __name__ == "__main__":
    PROMPT_ID = "pmpt_68d271bb23f48196bfaff4cd6ee7010d0d44235aeb8df7c7"  # your Prompt Library ID

    chat = OpenAILLMClient(PROMPT_ID)
    chat.load_model()

    print("🤖 Starting conversation...")
    print("Assistant:", chat.start_conversation())

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in {"quit", "exit"}:
            print("👋 Conversation ended.")
            break

        reply = chat.continue_conversation(user_input)
        print("Assistant:", reply)
