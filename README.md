# AI Starter Kit

This repository helps businesses quickly set up a clean, modular AI project. It provides a simple structure for managing prompts, loading them, and running AI-powered workflows.

## Features

- Organized prompt management
- Simple Python app to load and use prompts
- Example demos for common business use cases
- Easy to extend with new prompts and features

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/your-org/ai-starter-kit.git
   cd ai-starter-kit
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Set up environment variables:  
   Copy `.env.example` to `.env` and fill in your API key and model configuration:
   ```
   cp .env.example .env
   ```
   Edit `.env`:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   MODEL_NAME=gpt-3.5-turbo
   ```

## Usage

Run the main app:
```
python src/app.py
```

Or try an example demo:
```
python examples/customer_support_demo.py
```

## Environment Variables

- `OPENAI_API_KEY`: Your API key for the AI provider (e.g., OpenAI).
- `MODEL_NAME`: The model you want to use (e.g., `gpt-3.5-turbo`, `gpt-4`, etc).

You can set these in a `.env` file at the project root.  
The app uses [python-dotenv](https://pypi.org/project/python-dotenv/) to load these automatically.

## Prompt Structure

Prompts are stored as JSON files in the `prompts/` directory. Example (`prompts/customer_support.json`):

```json
{
  "name": "customer_support",
  "description": "Handle customer support queries.",
  "prompt": "You are a helpful support agent. Answer the following question: {question}"
}
```

## Adding New Prompts or Features

1. **Add a prompt:**  
   Create a new JSON file in `prompts/` following the structure above.

2. **Load the prompt:**  
   Use `src/prompt_loader.py` to load your new prompt.

3. **Create a demo:**  
   Add a new script in `examples/` to demonstrate your prompt.

4. **Extend functionality:**  
   Add utility functions in `src/utils.py` or expand `src/app.py` as needed.

---

Feel free to fork and adapt this kit for your business AI needs!
