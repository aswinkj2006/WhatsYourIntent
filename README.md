<p align="center">
  <img src="assets/readme/hero.svg" alt="WhatsYourIntent? — Zero-Shot SEO Search Intent Classifier" width="100%" />
</p>

<p align="center">
  <strong>Zero-shot SEO search intent classifier powered by Groq and Qwen 3.6 27B with explainable funnel reasoning.</strong>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="License: MIT" /></a>
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python 3.10+" />
  <img src="https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white" alt="Streamlit" />
  <a href="https://whatsyourintent.streamlit.app/"><img src="https://img.shields.io/badge/Live-Streamlit%20Cloud-FF4B4B" alt="Live Demo" /></a>
  <img src="https://img.shields.io/github/last-commit/aswinkj2006/WhatsYourIntent" alt="Last Commit" />
</p>

---

## Overview

**WhatsYourIntent?** analyzes any search query and classifies it into one of the four core SEO funnels—**Informational**, **Navigational**, **Commercial Investigation**, or **Transactional**—alongside a concise **AI Reasoning** explanation. Unlike generic NLI zero-shot models, it uses a tailored system prompt with `qwen/qwen3.6-27b` on Groq to catch bottom-of-the-funnel commercial and comparison signals.

> **Live Demo:** [whatsyourintent.streamlit.app](https://whatsyourintent.streamlit.app/)

## Screenshots / Preview

<!-- TODO: add screenshot of the Streamlit classifier results card -->

## Features

- **4-Funnel SEO Classification**: Maps queries to Informational, Navigational, Commercial Investigation, or Transactional intent.
- **Explainable Output**: Returns structured JSON with an AI reasoning summary explaining *why* the query belongs to that funnel.
- **Low-Latency Groq Inference**: Uses `groq` with `qwen/qwen3.6-27b` for fast responses.
- **Glassmorphic Dark UI**: Custom Streamlit CSS theme (`app.py`) with gradient typography and glass input styling.
- **Secrets Management**: Reads `GROQ_API_KEY` from `.streamlit/secrets.toml`.

## Tech Stack

| Layer | Technology |
|---|---|
| UI | Streamlit with custom glassmorphism CSS |
| LLM Inference | Groq Python SDK (`qwen/qwen3.6-27b`) |
| Language | Python 3.10+ |

## Getting Started

```bash
git clone https://github.com/aswinkj2006/WhatsYourIntent.git
cd WhatsYourIntent
pip install -r requirements.txt
```

Create `.streamlit/secrets.toml` with your Groq API key:

```toml
GROQ_API_KEY = "your_groq_api_key_here"
```

Run the app:

```bash
streamlit run app.py
```

## Project Structure

```text
├── assets/readme/       # README hero SVG
├── app.py               # Streamlit UI, custom CSS, and Groq classifier
└── requirements.txt     # Python dependencies (streamlit, groq)
```

## Contributing

Issues and pull requests are welcome.

## License

This project is licensed under the [MIT License](LICENSE).

## Author

**Aswin K J** — [@aswinkj2006](https://github.com/aswinkj2006)
