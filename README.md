# WhatsYourIntent? 🎯

An elegant, blazing-fast Zero-Shot Search Intent Classifier built for modern SEO, powered by Groq and Qwen 2.5/Llama 3.

![App Screenshot](https://raw.githubusercontent.com/streamlit/streamlit/develop/docs/static/img/streamlit-logo.png) <!-- Update this with your actual screenshot -->

## What it does
In SEO, understanding *why* a user is searching for a keyword (Search Intent) is the most critical factor for ranking. This tool uses Large Language Models (LLMs) to natively analyze any search query and classify it into one of the four main SEO funnels:

1. **Informational:** The user wants to learn or find an answer.
2. **Navigational:** The user is trying to get to a specific website or brand.
3. **Commercial Investigation:** The user is comparing products, reading reviews, or finding alternatives before buying.
4. **Transactional:** The user is ready to make a purchase.

Unlike traditional NLI zero-shot classifiers (which struggle with SEO nuances), this app uses a highly customized system prompt to mathematically force the LLM to prioritize bottom-of-the-funnel commercial signals. It also outputs an **AI Reasoning** sentence explaining *why* it chose that intent.

## Features
* ⚡ **Lightning Fast:** Uses the Groq API to run massive models (like Qwen 2.5 32B or Llama 3) in milliseconds.
* 🧠 **Native SEO Logic:** Perfectly understands complex comparisons like *"is s26 better compared to s23?"* and maps it straight to Commercial Investigation.
* 🎨 **Beautiful UI:** Built with Streamlit and styled with a custom, premium glassmorphism CSS theme.
* 🔒 **Secure:** Keeps your API key safe via `.streamlit/secrets.toml`.

## Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/WhatsYourIntent.git
cd WhatsYourIntent
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Add your Groq API Key
Create a directory named `.streamlit` and a file inside called `secrets.toml`:
```toml
# .streamlit/secrets.toml
GROQ_API_KEY = "your_groq_api_key_here"
```

### 4. Run the App
```bash
streamlit run app.py
```

## Built With
* [Streamlit](https://streamlit.io/)
* [Groq](https://groq.com/)
* Python 3
