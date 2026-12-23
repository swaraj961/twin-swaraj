from openai import OpenAI
from context import TWIN_SYSTEM_PROMPT
from tools import tools, handle_tool_calls
from styles import CSS, JS, EXAMPLES
from dotenv import load_dotenv
import os 
import gradio as gr

load_dotenv(override=True)

GEMINI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"
google_api_key = os.getenv('GOOGLE_API_KEY')
MODEL_NAME = "gemini-3.1-flash-lite"

openai = OpenAI(api_key=google_api_key, base_url=GEMINI_BASE_URL)

system = [{"role": "system", "content": TWIN_SYSTEM_PROMPT}]


def normalize_history(history):
    """Convert Gradio's tuple or message history into OpenAI message objects."""
    messages = []
    for item in history or []:
        if isinstance(item, dict):
            messages.append(item)
            continue

        if isinstance(item, (list, tuple)) and len(item) == 2:
            user_message, assistant_message = item
            if user_message:
                messages.append({"role": "user", "content": user_message})
            if assistant_message:
                messages.append({"role": "assistant", "content": assistant_message})
    return messages


def chat(message, history):
    messages = system + normalize_history(history) + [{"role": "user", "content": message}]
    response = openai.chat.completions.create(model=MODEL_NAME, messages=messages, tools=tools)
    while response.choices[0].finish_reason == "tool_calls":
        message = response.choices[0].message
        tool_calls = message.tool_calls
        results = handle_tool_calls(tool_calls)
        messages.append(message)
        messages.extend(results)
        response = openai.chat.completions.create(model=MODEL_NAME, messages=messages, tools=tools)
    return response.choices[0].message.content


if __name__ == "__main__":
    with gr.Blocks(css=CSS, js=JS, theme=gr.themes.Base()) as demo:
        gr.ChatInterface(
            chat,
            examples=EXAMPLES,
            cache_examples=False,
            title="Swaraj Routray",
            description="Senior Backend Engineer · Distributed systems · GenAI",
            chatbot=gr.Chatbot(show_label=False, height=520),
        )

    demo.launch()
