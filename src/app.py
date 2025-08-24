import sys
from prompt_loader import load_prompt

def main():
    if len(sys.argv) < 2:
        print("Usage: python app.py <prompt_name>")
        return
    prompt_name = sys.argv[1]
    prompt = load_prompt(prompt_name)
    if prompt:
        print(f"Loaded prompt '{prompt_name}':")
        print(prompt["prompt"])
    else:
        print(f"Prompt '{prompt_name}' not found.")

if __name__ == "__main__":
    main()
