import streamlit as st
from googletrans import Translator, LANGUAGES
from gtts import gTTS
import pyperclip

# Initialize Translator
translator = Translator()

# Page Title
st.set_page_config(page_title="Language Translation Tool")

# Heading
st.title("🌍 Language Translation Tool")

# Text Input
text = st.text_area("Enter Text")

# Language List
language_names = list(LANGUAGES.values())

# Source Language
source_lang = st.selectbox("Source Language", language_names)

# Target Language
target_lang = st.selectbox("Target Language", language_names)

# Convert Language Name to Language Code
source_code = list(LANGUAGES.keys())[language_names.index(source_lang)]
target_code = list(LANGUAGES.keys())[language_names.index(target_lang)]

# Translate Button
if st.button("Translate"):

    if text.strip() == "":
        st.warning("Please enter some text.")

    else:
        try:
            # Translate Text
            translated = translator.translate(
                text,
                src=source_code,
                dest=target_code
            )

            # Success Message
            st.success("Translation Successful ✅")

            # Display Translated Text
            st.subheader("Translated Text")
            st.write(translated.text)

            # Copy Button
            if st.button("Copy Text"):
                pyperclip.copy(translated.text)
                st.success("Copied to Clipboard!")

            # Text to Speech
            tts = gTTS(text=translated.text, lang=target_code)
            tts.save("output.mp3")

            # Audio Output
            audio_file = open("output.mp3", "rb")
            st.audio(audio_file.read(), format="audio/mp3")

        except Exception as e:
            st.error(f"Error: {e}")
