from llm.local.mistral import MistralLLMClient
from llm.local.dolphin import DolphinLlamaCppClient
from llm.local.llama_33_70b import Llama70BLLMClient
from llm.prompt.prompt import SYSTEM_PROMPT


def llm_generate(llm, messages):
    response = llm.generate(
            messages, 
            max_new_tokens=80,
            temperature=0.9
        )
    return response


if __name__ == "__main__":
    # Method 1: Direct instantiation
    llm = MistralLLMClient(device="auto")
    llm.load_model()

    # Same interface for all models
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "Hi"}
    ]
    

    print("Flirt AI")
    print("Type 'quit' to exit\n")

    while True:
        response = llm_generate(llm, messages)
        print(f"Flirt AI: {response}\n")
        messages.append({"role": "assistant", "content": response})

        user_input = input("You: ").strip()

        if user_input.lower() in ['quit', 'exit']:
            break

        if user_input:
            messages.append({"role": "user", "content": user_input})
