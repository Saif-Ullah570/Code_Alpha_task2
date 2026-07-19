# requirements: pip install requests gradio
import gradio as gr
import requests

LANGUAGES = {
    "Auto Detect": "auto",
    "English": "en",
    "Urdu": "ur",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Arabic": "ar",
    "Chinese": "zh",
    "Japanese": "ja",
    "Hindi": "hi",
    "Portuguese": "pt",
    "Russian": "ru",
    "Italian": "it",
    "Korean": "ko",
    "Turkish": "tr",
}

def translate_text(text, source_lang_name, target_lang_name):
    if not text.strip():
        return "⚠️ Please enter text to translate."
    
    source_code = LANGUAGES[source_lang_name]
    target_code = LANGUAGES[target_lang_name]
    
    if source_code == "auto":
        lang_pair = f"autodetect|{target_code}"
    else:
        lang_pair = f"{source_code}|{target_code}"
    
    try:
        url = "https://api.mymemory.translated.net/get"
        params = {"q": text, "langpair": lang_pair}
        response = requests.get(url, params=params, timeout=10)
        data = response.json()
        
        if data["responseStatus"] == 200:
            translated = data["responseData"]["translatedText"]
            match_quality = data["responseData"]["match"]
            return f"✅ Translation:\n\n{translated}\n\n---\n📊 Confidence: {match_quality * 100:.0f}%"
        else:
            return f"❌ Error: {data.get('responseDetails', 'Unknown error')}"
    
    except requests.exceptions.Timeout:
        return "❌ Request timed out. Please try again."
    except Exception as e:
        return f"❌ Error: {str(e)}"

with open("style.css", "r", encoding="utf-8") as f:
    css = f.read()

with gr.Blocks(
    title="Language Translation Tool",
    theme=gr.themes.Soft(),
    css=css
) as app:
    gr.Markdown("# 🌐 Language Translation Tool\nPowered by MyMemory Translation API")
    
    with gr.Row():
        source_lang = gr.Dropdown(
            choices=list(LANGUAGES.keys()),
            value="Auto Detect",
            label="Source Language"
        )
        target_lang = gr.Dropdown(
            choices=[k for k in LANGUAGES.keys() if k != "Auto Detect"],
            value="Urdu",
            label="Target Language"
        )
    
    input_text = gr.Textbox(
        label="Enter Text to Translate",
        placeholder="Type or paste your text here...",
        lines=5
    )
    
    translate_btn = gr.Button("🔄 Translate", variant="primary")
    
    output_text = gr.Textbox(
        label="Translation Result",
        lines=5,
        interactive=False
    )
    
    translate_btn.click(
        fn=translate_text,
        inputs=[input_text, source_lang, target_lang],
        outputs=output_text
    )
    
    gr.Examples(
        examples=[
            ["Hello, how are you?", "English", "Urdu"],
            ["Artificial Intelligence is the future.", "English", "French"],
            ["I love programming.", "English", "Spanish"],
        ],
        inputs=[input_text, source_lang, target_lang]
    )

if __name__ == "__main__":
    app.launch()