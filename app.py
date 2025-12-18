import streamlit as st
import pickle
import re
from googletrans import Translator

st.set_page_config(page_title="Language Detection & Translation 🌍")

@st.cache_resource
def load_models():
    with open("language_model.pkl", "rb") as f:
        model = pickle.load(f)
    with open("count_vectorizer.pkl", "rb") as f:
        cv = pickle.load(f)
    with open("label_encoder.pkl", "rb") as f:
        le = pickle.load(f)
    return model, cv, le

model, cv, le = load_models()
translator = Translator()

def preprocess_text(text):
    text = re.sub(r'[!@#$(),\n"%^*?\:;~`0-9]', ' ', text)
    text = re.sub(r'[[]]', ' ', text)
    text = text.lower()
    return text

def detect_language(text):
    processed = preprocess_text(text)
    X = cv.transform([processed]).toarray()
    return le.inverse_transform(model.predict(X))[0]

def translate_text(text, target_lang):
    return translator.translate(text, dest=target_lang).text

# UI
st.title("🌍 Language Detection & Translation")
st.write("Detect the language and translate it")

# Columns for side-by-side layout
col1, col2, col3 = st.columns([2, 1, 2])  # Wider input and output, narrower dropdown

with col1:
    text = st.text_area("Enter text", height=200)

with col2:
    target_language = st.selectbox(
        "Translate to",
        {
            "English": "en",
            "Hindi": "hi",
            "French": "fr",
            "Spanish": "es",
            "German": "de",
            "Telugu": "te"  # Added Telugu
        }.items(),
        format_func=lambda x: x[0]
    )[1]
    st.write("")  # empty space
    detect_btn = st.button("Detect & Translate")  # Button under the dropdown

with col3:
    translated_text_area = st.empty()  # Placeholder for translated text

if detect_btn:
    if text.strip() == "":
        st.warning("⚠️ Please enter text")
    else:
        detected = detect_language(text)
        translated = translate_text(text, target_language)
        st.success(f"✅ Detected Language: **{detected}**")
        translated_text_area.text_area("Translated Text", translated, height=200)
