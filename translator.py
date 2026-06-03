# translator.py
from langdetect import detect
from transformers import MarianMTModel, MarianTokenizer
import docx

# Supported languages mapping for MarianMT
LANGUAGE_CODES = {
    "English": "en",
    "Japanese": "ja",
    "German": "de",
    "French": "fr",
    "Spanish": "es",
    "Chinese": "zh",
}

# Cache loaded models to avoid reloading each time
loaded_models = {}

def get_model(src_lang, tgt_lang):
    code_src = LANGUAGE_CODES.get(src_lang, "en")
    code_tgt = LANGUAGE_CODES.get(tgt_lang, "en")
    model_name = f"Helsinki-NLP/opus-mt-{code_src}-{code_tgt}"

    if model_name not in loaded_models:
        tokenizer = MarianTokenizer.from_pretrained(model_name)
        model = MarianMTModel.from_pretrained(model_name)
        loaded_models[model_name] = (model, tokenizer)
    return loaded_models[model_name]

def translate_text(text, source_lang, target_lang, tone="Neutral"):
    # Detect language if needed
    detected_lang = detect(text) if source_lang == "Auto Detect" else source_lang

    # Get MarianMT model
    model, tokenizer = get_model(detected_lang, target_lang)

    # Tokenize and translate
    tokens = tokenizer.prepare_seq2seq_batch([text], return_tensors="pt")
    translation = model.generate(**tokens)
    translated_text = tokenizer.decode(translation[0], skip_special_tokens=True)

    # Add tone info if desired
    if tone != "Neutral":
        translated_text = f"[Tone: {tone}] {translated_text}"

    return translated_text, detected_lang

def translate_file(file, source_lang, target_lang, tone="Neutral"):
    # Handle txt file
    if file.type == "text/plain":
        content = file.read().decode("utf-8")
    # Handle docx file
    elif file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        doc = docx.Document(file)
        content = "\n".join([p.text for p in doc.paragraphs])
    else:
        raise ValueError("Unsupported file type. Only txt and docx allowed.")

    translated_text, detected_lang = translate_text(content, source_lang, target_lang, tone)
    return translated_text, detected_lang
