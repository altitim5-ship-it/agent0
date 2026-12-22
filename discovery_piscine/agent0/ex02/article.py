import os
import sys
import json
import urllib.request
import urllib.error

GROQ_URL   = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
TEMPERATURE = 0.7
MAX_TOKENS = 800
HTML_OUTPUT_FILE = "index.html"
HTML_PLACEHOLDER = "<!-- AI_OUTPUT -->"

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>The Newsroom</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">AI-Generated Press</p>
            <h1 class="publication-name">The Newsroom</h1>
            <p class="publication-tagline">Powered by prompts. Written by you.</p>
        </div>
    </header>
    <main class="container">
        <article class="article-card">
            <div class="article-meta">
                <span class="article-section">Breaking News</span>
                <span class="article-date" id="article-date"></span>
            </div>
            <div class="article-body">
                <!-- AI_OUTPUT -->
            </div>
        </article>
    </main>
    <footer class="site-footer">
        <p>Agentic 0x0 &mdash; Hello, World! &mdash; Discovery Piscine AI</p>
    </footer>
    <script>
        const dateEl = document.getElementById("article-date");
        if (dateEl) {
            const now = new Date();
            dateEl.textContent = now.toLocaleDateString("en-GB", {
                weekday: "long", year: "numeric", month: "long", day: "numeric"
            });
        }
    </script>
</body>
</html>
"""

def load_env() -> None:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    for candidate in [os.path.join(script_dir, ".env"), os.path.join(parent_dir, ".env")]:
        if os.path.exists(candidate):
            with open(candidate, "r", encoding="utf-8-sig") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#") and "=" in line:
                        key, value = line.split("=", 1)
                        os.environ[key.strip()] = value.strip()
            return
    print("[ERROR] .env file not found.")
    sys.exit(1)

def get_api_key() -> str:
    key = os.environ.get("GROQ_API_KEY", "").strip()
    if not key or key in ("gsk_your_actual_key_here", "your_key_here"):
        print("[ERROR] GROQ_API_KEY is missing or still a placeholder in .env")
        sys.exit(1)
    return key

def call_ai(system_prompt: str, user_prompt: str) -> str:
    api_key = get_api_key()
    payload = json.dumps({
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user", "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
    }).encode("utf-8")
    req = urllib.request.Request(
        GROQ_URL, data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "python-urllib/3",
        },
    )
    print("Sending your prompt to the AI...")
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        return data["choices"][0]["message"]["content"].strip()

def inject_into_html(content: str, html_file: str = HTML_OUTPUT_FILE) -> None:
    formatted = "\n".join(
        f"        <p>{line.strip()}</p>" if line.strip() else "        <br>"
        for line in content.split("\n")
    )
    updated_html = HTML_TEMPLATE.replace(HTML_PLACEHOLDER, formatted)
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(updated_html)
    print(f"Result injected into '{html_file}'.")

SYSTEM_PROMPT = """
You are Mohammad Altiti, a journalist specializing in Artificial Intelligence and Emerging Tech for Amman Tech Pulse. Your writing style is analytical, clear, and engaging. With a background in software development and coding bootcamps, you translate complex technical breakthroughs into practical stories for everyday readers, focusing on how automation and smart tools reshape the way people learn and work.
"""

USER_PROMPT = """
Here is the event I want you to cover:

Last week at 42 Amman, students kicked off the AI Discovery Piscine by building their very first prompt-engineered newsroom tools. Within a few hours, beginners who had never touched an LLM configuration learned how to transform vague instructions into structured journalist personas. The room was filled with lively debates as peers tested how slight changes in wording completely altered the AI's tone and accuracy.

Write a punchy title and a 3-sentence introduction for this article.
The tone and style must match my journalist persona.
"""

if __name__ == "__main__":
    load_env()
    result = call_ai(SYSTEM_PROMPT, USER_PROMPT)
    inject_into_html(result)



