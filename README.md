# Swaraj Routray — Digital Twin

An AI-powered digital twin that answers questions about Swaraj Routray’s career, engineering experience, technical skills, and projects.

## Live demo

Try it here: **[twin-swaraj.onrender.com](https://twin-swaraj.onrender.com/)**

## UI preview

![Digital Twin UI preview](docs/ui-snapshot.svg)

The interface is designed as a focused, responsive chat experience with:

- A clear professional identity and role summary
- Distinct assistant and visitor message bubbles
- Suggested questions for first-time visitors
- Mobile-friendly layout and accessible contrast
- Server-side rate limiting to protect the model API

## What it does

The digital twin uses Swaraj’s LinkedIn profile and personal summary as context. It can discuss:

- Backend engineering and distributed systems
- Java, Spring Boot, Apache Kafka, Camunda, and Drools
- High-throughput microservices and event-driven architecture
- Reliability, concurrency, performance, and database optimization
- Production GenAI and LLM pipelines
- How to get in touch

If a visitor asks for contact, the app can record their email through the Pushover integration. Unknown career questions are also recorded for follow-up.

## Architecture

```text
Visitor
  ↓
Gradio chat interface
  ↓
Python chat handler + rate limiter
  ↓
Gemini API through its OpenAI-compatible endpoint
  ↓
Career context from summary.txt and linkedin.pdf
```

The app is built with Python, Gradio, OpenAI’s Python client, Gemini, and PyPDF.

## Run locally

```bash
git clone https://github.com/swaraj961/twin-swaraj.git
cd twin-swaraj
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Create a `.env` file locally:

```env
GOOGLE_API_KEY=your_google_api_key
PUSHOVER_USER=your_pushover_user
PUSHOVER_TOKEN=your_pushover_token
```

Never expose these values in frontend code or commit them to GitHub.

## Rate limiting

The chat currently allows 10 questions per visitor/IP address per minute. The limit is enforced on the server before a model request is sent. The in-memory limiter is suitable for a single Render instance; Redis or Upstash would be the next step for multi-instance production deployments.

## Embed it on another website

The deployed app can be embedded into a portfolio or personal website with an iframe:

```html
<iframe
  src="https://twin-swaraj.onrender.com/"
  title="Swaraj Routray Digital Twin"
  style="width:100%; height:760px; border:0; border-radius:24px;"
></iframe>
```

The API key remains on the Render server; it is never sent to the browser.

## Project structure

| File | Purpose |
| --- | --- |
| `app.py` | Gradio app, chat handler, and rate limiting |
| `styles.py` | UI styling, JavaScript, and suggested prompts |
| `context.py` | Builds the digital twin system prompt from career data |
| `tools.py` | Pushover tools for contact and unknown-question capture |
| `summary.txt` | Short personal and professional summary |
| `linkedin.pdf` | LinkedIn profile source material |

## Deployment

The app is configured to run as a Python web service on Render. Pushes to `main` trigger a new deployment. Set the environment variables from the local setup section in the Render service settings before starting the app.
