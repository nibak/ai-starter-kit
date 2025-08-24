import os
from dotenv import load_dotenv
from src.prompt_loader import load_prompt
from src.utils import format_prompt

def main():
    load_dotenv()
    model_name = os.getenv("MODEL_NAME", "gpt-3.5-turbo")
    prompt = load_prompt("marketing_copy")
    if not prompt:
        print("Prompt not found.")
        return
    product_description = "A smart water bottle that tracks your hydration."
    filled_prompt = format_prompt(prompt["prompt"], product_description=product_description)
    print(f"Using model: {model_name}")
    print("Prompt to send to AI model:")
    print(filled_prompt)

if __name__ == "__main__":
    main()
