import streamlit as st
from deep_translator import GoogleTranslator

st.set_page_config(page_title="Language Translator", page_icon="🌍")

st.title("🌍 Language Translation Tool")

text = st.text_area("Enter text to translate:")

target_lang = st.selectbox(
    "Select target language:",
    ["ta (Tamil)", "hi (Hindi)", "fr (French)", "es (Spanish)", "de (German)"]
)

if st.button("Translate"):
    if text:
        lang_code = target_lang.split()[0]
        translated = GoogleTranslator(source='auto', target=lang_code).translate(text)
        st.success(f"Translated Text: {translated}")
    else:
        st.warning("Please enter some text")