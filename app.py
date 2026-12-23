from collections import defaultdict, deque
from openai import OpenAI
from context import TWIN_SYSTEM_PROMPT
from tools import tools, handle_tool_calls
from styles import CSS, JS, EXAMPLES
from dotenv import load_dotenv
import os 
from time import monotonic
import gradio as gr

load_dotenv(override=True)

GEMINI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"
google_api_key = os.getenv('GOOGLE_API_KEY')
MODEL_NAME = "gemini-3.1-flash-lite"

openai = OpenAI(api_key=google_api_key, base_url=GEMINI_BASE_URL)

system = [{"role": "system", "content": TWIN_SYSTEM_PROMPT}]

REQUEST_LIMIT = 10
REQUEST_WINDOW_SECONDS = 60
request_log = defaultdict(deque)


def is_rate_limited(request: gr.Request):
    """Allow a small burst per visitor while protecting the model API."""
    now = monotonic()
    client_ip = (
        request.client.host
        if request and request.client
        else getattr(request, "session_hash", None) or "unknown"
    )
    timestamps = request_log[client_ip]

    while timestamps and now - timestamps[0] >= REQUEST_WINDOW_SECONDS:
        timestamps.popleft()

    if len(timestamps) >= REQUEST_LIMIT:
        return True

    timestamps.append(now)
    return False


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


def chat(message, history, request: gr.Request):
    if is_rate_limited(request):
        return "You’ve reached the limit of 10 questions per minute. Please try again shortly."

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
