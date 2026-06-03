# app.py
import streamlit as st
from translator import translate_text, translate_file
import base64

st.set_page_config(
    page_title="🌐 Pro Translator",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 Pro Translator - AI Multilingual Translator")

# Sidebar
st.sidebar.header("Options")
mode = st.sidebar.radio("Mode", ["Text Translation", "File Translation"])
source_lang = st.sidebar.selectbox("Input Language", ["Auto Detect", "English", "Japanese", "German", "French", "Spanish", "Chinese"])
target_lang = st.sidebar.selectbox("Translate To", ["English", "Japanese", "German", "French", "Spanish", "Chinese"])
tone = st.sidebar.selectbox("Tone / Style", ["Neutral", "Formal", "Casual", "Technical"])

# ----- Text Translation -----
if mode == "Text Translation":
    text = st.text_area("Enter text to translate:", height=200)

    if st.button("Translate"):
        if not text.strip():
            st.warning("Please enter some text!")
        else:
            try:
                translated_text, detected_lang = translate_text(text, source_lang, target_lang, tone)
                st.success("✅ Translation Successful!")
                
                # Side-by-side display
                col1, col2 = st.columns(2)
                col1.markdown("### Original Text")
                col1.write(text)
                col2.markdown("### Translated Text")
                col2.write(translated_text)
                st.caption(f"Detected language: `{detected_lang}` | Tone: `{tone}`")

                # Download button
                b64 = base64.b64encode(translated_text.encode()).decode()
                st.markdown(f'<a href="data:file/txt;base64,{b64}" download="translation.txt">💾 Download Translation</a>', unsafe_allow_html=True)

            except Exception as e:
                st.error("❌ Translation failed")
                st.code(str(e))

# ----- File Translation -----
elif mode == "File Translation":
    uploaded_file = st.file_uploader("Upload your file (txt or docx)", type=["txt", "docx"])
    if uploaded_file and st.button("Translate File"):
        try:
            translated_text, detected_lang = translate_file(uploaded_file, source_lang, target_lang, tone)
            st.success("✅ File Translation Complete!")
            
            # Show original & translated side by side
            col1, col2 = st.columns(2)
            col1.markdown("### Original Content")
            col1.text_area("", uploaded_file.getvalue().decode("utf-8") if uploaded_file.type=="text/plain" else "See docx content", height=300)
            col2.markdown("### Translated Content")
            col2.text_area("", translated_text, height=300)

            # Download button
            b64 = base64.b64encode(translated_text.encode()).decode()
            st.markdown(f'<a href="data:file/txt;base64,{b64}" download="translated_file.txt">💾 Download Translated File</a>', unsafe_allow_html=True)

        except Exception as e:
            st.error("❌ File translation failed")
            st.code(str(e))
