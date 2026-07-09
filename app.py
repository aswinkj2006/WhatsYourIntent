import streamlit as st
import groq
import json

# Set page config
st.set_page_config(
    page_title="WhatsYourIntent?",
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
            radial-gradient(at 50% 0%, hsla(240, 49%, 30%,0.5) 0, transparent 50%), 
            radial-gradient(at 100% 0%, hsla(180, 49%, 30%,0.5) 0, transparent 50%);
        color: #f8fafc;
    }

    h1 {
        text-align: center;
        background: -webkit-linear-gradient(45deg, #3b82f6, #09aa81, #11a2a2);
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

/* Glass input styling */
.stTextInput {
    position: relative;
    overflow: hidden;
    background: transparent !important;
    border: 1px solid rgba(255, 255, 255, 0.10);
    border-radius: 20px;
    padding: 0.4rem 0.8rem;
    box-shadow:
        0 18px 40px rgba(2, 6, 23, 0.45),
        inset 0 1px 0 rgba(255, 255, 255, 0.12);
    transition: all 0.3s ease;
}

/* Remove ALL Streamlit/BaseWeb backgrounds */
.stTextInput > div,
.stTextInput > div > div,
div[data-baseweb="input"],
div[data-baseweb="base-input"] {
    background: transparent !important;
    background-color: transparent !important;
    border: none !important;
    box-shadow: none !important;
}

/* Actual text field */
.stTextInput input,
div[data-baseweb="input"] input,
div[data-baseweb="base-input"] input {
    background: transparent !important;
    background-color: transparent !important;
    color: white !important;
    border: none !important;
    box-shadow: none !important;
    padding: 0.95rem 1rem;
    font-size: 1.1rem;
}

/* Placeholder */
.stTextInput input::placeholder {
    color: rgba(226,232,240,0.6) !important;
}

/* Focus */
.stTextInput:focus-within {
    border-color: rgba(59,130,246,.5);
    box-shadow:
        0 22px 48px rgba(2,6,23,.55),
        0 0 0 1px rgba(59,130,246,.2),
        inset 0 1px 0 rgba(255,255,255,.18);
}

.stTextInput input:focus {
    outline: none !important;
    box-shadow: none !important;
}
    
/* Form and Button styling */
.stForm {
    border: none;
    padding: 0;
    background: transparent;
}

/* Center the submit button wrapper */
div[data-testid="stFormSubmitButton"] {
    display: flex !important;
    justify-content: center !important;
    align-items: center;
    width: 100%;
}

/* Button */
div[data-testid="stFormSubmitButton"] > button {
    background: linear-gradient(90deg, #057a40, #05407a);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 12px 24px;
    font-size: 1.1rem;
    font-weight: 600;

    width: 18s0px !important;
    margin: 0 !important;

    transition: all 0.3s ease;
    box-shadow: 0 4px 15px rgba(139, 92, 246, 0.1);
}

div[data-testid="stFormSubmitButton"] > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(0,153,153,.2);
    color: white;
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
st.markdown("<div class='subtitle'>Zero-Shot Search Intent Classifier</div>", unsafe_allow_html=True)

# Input section
st.write("")
with st.form(key="intent_form"):
    keyword = st.text_input("Enter a search query to analyze:", placeholder="e.g., best AI SEO tools for startups 2026", label_visibility="collapsed")
    st.write("")
    submitted = st.form_submit_button("Analyze Intent")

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
    Built by Aswin K J
</div>
""", unsafe_allow_html=True)
