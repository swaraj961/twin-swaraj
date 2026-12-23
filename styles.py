"""Styling constants for the digital twin Gradio app."""

GOLD = "#ecad0a"
BLUE = "#209dd7"
PURPLE = "#753991"

EXAMPLES = [
    "Tell me about your background and experience.",
    "What kinds of projects are you working on now?",
    "What are your strongest technical skills?",
    "How can I get in touch with you?",
]

CSS = """
:root {
  --twin-accent: #6ee7b7;
  --twin-accent-strong: #34d399;
  --twin-sky: #7dd3fc;
  --twin-bg: #07111f;
  --twin-surface: rgba(13, 29, 45, 0.82);
  --twin-surface-2: #10253a;
  --twin-border: rgba(145, 190, 215, 0.17);
  --twin-border-strong: rgba(145, 190, 215, 0.32);
  --twin-text: #f2f7fb;
  --twin-muted: #91a9ba;
}

/* Keep the app dark even when the host browser prefers light mode. */
body:not(.dark) {
  --twin-bg: #07111f;
  --twin-surface: rgba(13, 29, 45, 0.82);
  --twin-surface-2: #10253a;
  --twin-border: rgba(145, 190, 215, 0.17);
  --twin-border-strong: rgba(145, 190, 215, 0.32);
  --twin-text: #f2f7fb;
  --twin-muted: #91a9ba;
}

footer, .built-with, .show-api, .api-docs { display: none !important; }

html, body, gradio-app {
  background:
    radial-gradient(circle at 10% 0%, rgba(52, 211, 153, 0.13), transparent 30rem),
    radial-gradient(circle at 92% 8%, rgba(125, 211, 252, 0.12), transparent 28rem),
    var(--twin-bg) !important;
  color: var(--twin-text) !important;
}

.gradio-container {
  background: transparent !important;
  color: var(--twin-text) !important;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
  width: min(100% - 40px, 1060px) !important;
  max-width: 1060px !important;
  min-width: 0 !important;
  margin: 0 auto !important;
  padding: 58px 0 72px !important;
}
.gradio-container .main, .gradio-container .contain, .gradio-container .wrap {
  width: 100% !important;
  max-width: 100% !important;
  min-width: 0 !important;
}
.gradio-container * { min-width: 0; }

/* ---------- Hero ---------- */
.gradio-container h1 {
  color: var(--twin-text) !important;
  font-size: clamp(34px, 5vw, 52px) !important;
  line-height: 1.05 !important;
  font-weight: 750 !important;
  letter-spacing: -0.055em !important;
  margin: 0 0 12px !important;
  text-align: left !important;
}
.gradio-container h1::before {
  content: 'DIGITAL TWIN';
  display: block;
  color: var(--twin-accent);
  font-family: 'SF Mono', 'Roboto Mono', Menlo, monospace;
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.22em;
  line-height: 1;
  margin-bottom: 17px;
}
.gradio-container h1 + p,
.gradio-container h1 ~ p {
  color: var(--twin-muted) !important;
  font-size: 15px !important;
  letter-spacing: 0.01em;
  margin: 0 0 28px !important;
}

/* ---------- Structural surfaces ---------- */
.block, .form { background: transparent !important; box-shadow: none !important; }
.chatbot, .chatbot.block {
  background: var(--twin-surface) !important;
  border: 1px solid var(--twin-border) !important;
  border-radius: 22px !important;
  box-shadow: 0 24px 70px rgba(0, 0, 0, 0.24), inset 0 1px 0 rgba(255,255,255,0.04) !important;
  min-height: 520px !important;
  overflow: hidden !important;
}

/* ---------- Chatbot ---------- */
.chatbot > .block-label,
.chatbot > label,
.chatbot .label-wrap,
.chatbot .block-label,
.chatbot > .label-container {
  display: none !important;
}
.chatbot .placeholder, .chatbot .placeholder * { color: var(--twin-muted) !important; }

.message-row,
.message-row > div,
.message-row .role,
.message-wrap, .bubble-wrap {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
}

.message-row .message,
.message-row .message-bubble,
.message-row .bubble {
  border: 1px solid transparent !important;
  border-radius: 16px !important;
  box-shadow: none !important;
  font-size: 15px !important;
  line-height: 1.62 !important;
  padding: 16px 18px !important;
}

.message-row.user-row .message,
.message-row.user-row .message-bubble,
.message-row.user-row .bubble,
.message-row[data-role="user"] .message,
.message-row[data-role="user"] .message-bubble {
  background: linear-gradient(135deg, #167d6a, #17608a) !important;
  border-color: rgba(125, 211, 252, 0.25) !important;
  color: #f5fffc !important;
}

.message-row.bot-row .message,
.message-row.bot-row .message-bubble,
.message-row.bot-row .bubble,
.message-row[data-role="assistant"] .message,
.message-row[data-role="assistant"] .message-bubble {
  background: var(--twin-surface-2) !important;
  border-color: var(--twin-border) !important;
  color: var(--twin-text) !important;
}

.message-row.bot-row .message,
.message-row.bot-row .bubble,
.message-row.bot-row .message-bubble,
.message-row[data-role="assistant"] .message,
.message-row[data-role="assistant"] .bubble,
.message-row[data-role="assistant"] .message-bubble {
  border-left: 2px solid var(--twin-accent-strong) !important;
}

.message-row .message,
.message-row .message-bubble,
.message-row .bubble {
  font-size: 15px !important;
  line-height: 1.62 !important;
}
.message-row .message p,
.message-row .message-bubble p,
.message-row .bubble p,
.message-row .prose p {
  font-size: 15px !important;
  line-height: 1.62 !important;
  margin: 0 0 10px !important;
  color: inherit !important;
}
.message-row .message p:last-child,
.message-row .message-bubble p:last-child,
.message-row .bubble p:last-child,
.message-row .prose p:last-child { margin-bottom: 0 !important; }

/* Strip stray internal borders/backgrounds from anything inside a bubble */
.message-row .message *,
.message-row .message-bubble *,
.message-row .bubble * {
  background: transparent !important;
  border-color: transparent !important;
  box-shadow: none !important;
  color: inherit !important;
}
.message-row .message a,
.message-row .message-bubble a {
  color: var(--twin-accent) !important;
  text-decoration: underline;
}

/* ---------- Composer ---------- */
.input-row,
.gr-input-row,
.chat-input-row,
form[class*="input"] { align-items: stretch !important; }

textarea, input[type="text"] {
  background: rgba(13, 29, 45, 0.92) !important;
  border: 1px solid var(--twin-border-strong) !important;
  border-radius: 15px !important;
  color: var(--twin-text) !important;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
  font-size: 15px !important;
  padding: 15px 17px !important;
  line-height: 1.45 !important;
  min-height: 56px !important;
  transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
}
textarea:focus, input[type="text"]:focus {
  border-color: var(--twin-accent) !important;
  outline: none !important;
  box-shadow: 0 0 0 3px rgba(110, 231, 183, 0.13) !important;
}
textarea::placeholder, input::placeholder { color: var(--twin-muted) !important; }

button.submit,
button.submit-button,
.submit-button,
button.primary,
button[variant="primary"],
button.lg.primary {
  background: var(--twin-accent) !important;
  border: 1px solid var(--twin-accent) !important;
  border-radius: 15px !important;
  color: #062018 !important;
  min-height: 56px !important;
  min-width: 62px !important;
  padding: 0 18px !important;
  transition: background 0.2s ease, transform 0.2s ease !important;
}
button.submit:hover,
button.submit-button:hover,
.submit-button:hover,
button.primary:hover,
button[variant="primary"]:hover,
button.lg.primary:hover {
  background: #a7f3d0 !important;
  border-color: #a7f3d0 !important;
  color: #062018 !important;
  transform: translateY(-1px);
}
button.submit svg,
button.submit-button svg,
.submit-button svg,
button.primary svg,
button[variant="primary"] svg {
  width: 18px !important;
  height: 18px !important;
  margin: 0 auto !important;
  display: block !important;
  align-self: center !important;
  color: #062018 !important;
  fill: currentColor !important;
  stroke: currentColor !important;
}

.examples, .examples-holder, [data-testid="examples"] {
  background: transparent !important;
  padding: 0 !important;
  margin-top: 20px !important;
}
.examples table, .examples-table { background: transparent !important; border: 0 !important; }
.examples button, .example, .examples td button, [data-testid="examples"] button {
  background: rgba(13, 29, 45, 0.64) !important;
  border: 1px solid var(--twin-border) !important;
  color: var(--twin-text) !important;
  border-radius: 999px !important;
  text-transform: none !important;
  letter-spacing: 0 !important;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
  font-size: 13px !important;
  font-weight: 400 !important;
  padding: 10px 15px !important;
  text-align: left !important;
  min-height: 0 !important;
  align-self: auto !important;
  display: inline-block !important;
  transition: border-color 0.2s ease, background 0.2s ease, transform 0.2s ease !important;
}
.examples button:hover, .example:hover, [data-testid="examples"] button:hover {
  border-color: var(--twin-sky) !important;
  color: var(--twin-sky) !important;
  background: rgba(16, 37, 58, 0.95) !important;
  transform: translateY(-1px);
}

.icon-button, .chatbot .icon-button {
  color: var(--twin-muted) !important;
  background: transparent !important;
  border: 0 !important;
  min-height: 0 !important;
  align-self: auto !important;
  padding: 4px !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
}
.icon-button:hover, .chatbot .icon-button:hover { color: var(--twin-accent) !important; }

::-webkit-scrollbar { width: 10px; height: 10px; }
::-webkit-scrollbar-track { background: var(--twin-bg); }
::-webkit-scrollbar-thumb { background: var(--twin-border-strong); border-radius: 999px; }
::-webkit-scrollbar-thumb:hover { background: var(--twin-accent-strong); }

::selection { background: var(--twin-accent); color: #062018; }

@media (max-width: 640px) {
  .gradio-container { width: min(100% - 28px, 1060px) !important; padding: 34px 0 42px !important; }
  .gradio-container h1 { font-size: 38px !important; }
  .gradio-container h1::before { margin-bottom: 14px; }
  .chatbot, .chatbot.block { min-height: 480px !important; border-radius: 18px !important; }
  .message-row .message, .message-row .message-bubble, .message-row .bubble { padding: 13px 14px !important; font-size: 14px !important; }
  .message-row .message p, .message-row .message-bubble p, .message-row .bubble p, .message-row .prose p { font-size: 14px !important; }
  .examples button, .example, .examples td button, [data-testid="examples"] button { display: block !important; width: 100% !important; margin-bottom: 8px !important; }
}
"""

JS = """
() => {
  document.title = 'Digital Twin';

  const focusInput = () => {
    const areas = document.querySelectorAll('textarea');
    if (areas.length) areas[areas.length - 1].focus();
  };
  setTimeout(focusInput, 300);

  // Re-focus the message field whenever Gradio re-enables it
  // (i.e. after the assistant finishes responding).
  const watchTextarea = (area) => {
    if (area.dataset.twinWatched) return;
    area.dataset.twinWatched = '1';
    let wasDisabled = area.disabled || area.readOnly;
    new MutationObserver(() => {
      const isDisabled = area.disabled || area.readOnly;
      if (wasDisabled && !isDisabled) area.focus();
      wasDisabled = isDisabled;
    }).observe(area, { attributes: true, attributeFilter: ['disabled', 'readonly'] });
  };

  const scan = () => document.querySelectorAll('textarea').forEach(watchTextarea);
  setTimeout(scan, 500);
  new MutationObserver(scan).observe(document.body, { childList: true, subtree: true });
}
"""
