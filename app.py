import streamlit as st
import groq
import json

# Set page config
st.set_page_config(
    page_title="WhatsYourIntent? | AI SEO Intent Classifier",
    page_icon="❓",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Load default key from Streamlit secrets
try:
    api_key = st.secrets.get("GROQ_API_KEY", "")
except Exception:
    api_key = ""

# Hardcoded model choice
model_choice = "qwen/qwen3.6-27b"

# Inject custom CSS for premium aesthetic
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* Modern Dark Theme with subtle gradients */
    .stApp {
        background-color: #0f172a;
        background-image: 
            radial-gradient(at 0% 0%, hsla(253,16%,7%,1) 0, transparent 50%), 
            radial-gradient(at 50% 0%, hsla(225,39%,30%,0.5) 0, transparent 50%), 
            radial-gradient(at 100% 0%, hsla(339,49%,30%,0.5) 0, transparent 50%);
        color: #f8fafc;
    }

    h1 {
        text-align: center;
        background: -webkit-linear-gradient(45deg, #3b82f6, #8b5cf6, #ec4899);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        font-size: 3.5rem !important;
        padding-bottom: 0.5rem;
        margin-bottom: 0;
    }
    
    .subtitle {
        text-align: center;
        color: #94a3b8;
        font-size: 1.2rem;
        margin-bottom: 3rem;
        font-weight: 300;
    }

    /* Input styling */
    .stTextInput > div > div > input {
        background-color: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 12px;
        color: white;
        padding: 15px 20px;
        font-size: 1.1rem;
        transition: all 0.3s ease;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #8b5cf6;
        box-shadow: 0 0 15px rgba(139, 92, 246, 0.3);
    }
    
    /* Form and Button styling */
    [data-testid="stForm"] {
        border: none;
        padding: 0;
        background-color: transparent;
    }

    .stButton > button, [data-testid="stFormSubmitButton"] > button {
        background: linear-gradient(90deg, #3b82f6, #8b5cf6);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 12px 24px;
        font-size: 1.1rem;
        font-weight: 600;
        width: 100%;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(139, 92, 246, 0.3);
    }
    
    .stButton > button:hover, [data-testid="stFormSubmitButton"] > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(139, 92, 246, 0.5);
        border: none;
        color: white;
    }
    
    .stButton > button:focus, [data-testid="stFormSubmitButton"] > button:focus {
        color: white;
        border: none;
    }

    /* Result Card styling */
    .result-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 16px;
        padding: 2rem;
        margin-top: 2rem;
        animation: slideUp 0.5s ease;
        text-align: center;
    }
    
    .intent-title {
        font-size: 1.1rem;
        color: #94a3b8;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 1rem;
    }
    
    .intent-top {
        font-size: 2.5rem;
        font-weight: 800;
        background: -webkit-linear-gradient(45deg, #10b981, #3b82f6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }
    
    .confidence {
        color: #e2e8f0;
        font-size: 1.1rem;
        font-weight: 600;
    }

    @keyframes slideUp {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    /* Progress bar custom styling */
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #3b82f6, #8b5cf6);
    }
</style>
""", unsafe_allow_html=True)

# Application Header
st.markdown("<h1>WhatsYourIntent?</h1>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Zero-Shot Search Intent Classifier for FlyRank</div>", unsafe_allow_html=True)

# Input section
st.write("")
with st.form(key="intent_form"):
    keyword = st.text_input("Enter a search query to analyze:", placeholder="e.g., best AI SEO tools for startups 2026", label_visibility="collapsed")
    st.write("")
    submitted = st.form_submit_button("Analyze Intent ✨")

# System prompt to define the SEO logic perfectly
system_prompt = """You are an expert SEO AI. Classify the user's search query into ONE of these 4 intents:
1. Informational: Learning educational info, asking a question, how-tos.
2. Navigational: Finding a specific website, brand, or login page.
3. Commercial Investigation: Comparing products, reading reviews, finding alternatives (e.g. "is X better than Y").
4. Transactional: Buying a product, pricing, purchasing.

IMPORTANT: If the query compares products/services or asks for the "best", it MUST be classified as "Commercial Investigation".

Respond ONLY in strict JSON format:
{
  "intent": "The Intent Name",
  "confidence": 0.95,
  "explanation": "A 1-sentence explanation of why this intent was chosen."
}"""

if submitted:
    if not api_key:
        st.error("⚠️ Please configure your GROQ_API_KEY in `.streamlit/secrets.toml` to analyze keywords.")
    elif keyword.strip():
        with st.spinner("Analyzing semantics with Qwen 3.6..."):
            try:
                client = groq.Groq(api_key=api_key)
                
                response = client.chat.completions.create(
                    model=model_choice,
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": f"Keyword: '{keyword.strip()}'"}
                    ],
                    response_format={"type": "json_object"},
                    temperature=0
                )
                
                result = json.loads(response.choices[0].message.content)
                top_intent = result.get('intent', 'Unknown')
                confidence = float(result.get('confidence', 0.0))
                explanation = result.get('explanation', 'No explanation provided.')
                
                # Display Result Card
                st.markdown(f"""
                <div class="result-card">
                    <div class="intent-title">Primary Search Intent</div>
                    <div class="intent-top">{top_intent}</div>
                    <div class="confidence">Confidence: {confidence * 100:.1f}%</div>
                </div>
                """, unsafe_allow_html=True)
                
                st.write("")
                st.info(f"**AI Reasoning:** {explanation}")
                
            except Exception as e:
                st.error(f"Error calling Groq API: {e}")
    else:
        st.warning("Please enter a keyword to analyze.")

# Footer
st.markdown("""
<div style="text-align: center; margin-top: 4rem; color: #64748b; font-size: 0.9rem;">
    Powered by Groq & Qwen 3.6 • Built for FlyRank
</div>
""", unsafe_allow_html=True)
