# AI Text Humaniser

An AI-powered text humaniser built with Python, Streamlit, and the Gemini API. It rewrites AI-generated text into natural, human-sounding content with adjustable tone and rewrite intensity, all through a clean, custom-designed dark UI.

## Features

- Rewrites AI-generated text to sound more natural and human
- Adjustable tone: Casual, Professional, Friendly, Academic, Conversational, Witty
- Rewrite strength slider (light edit to heavy rewrite)
- Model selection (Gemini 2.0 Flash / 1.5 Flash / 1.5 Pro)
- Word count for input and output
- Download the humanised text as a `.txt` file
- Custom gradient-accented, dark-themed UI (not default Streamlit styling)

## Tech Stack

- **Python**
- **Streamlit** — UI framework
- **Google Generative AI SDK (Gemini API)** — text generation
- **python-dotenv** — environment variable management

## Setup

### 1. Clone the repository
```bash
git clone https://github.com/your-username/ai-text-humaniser.git
cd ai-text-humaniser
```

### 2. Install dependencies
```bash
pip install streamlit google-generativeai python-dotenv
```

### 3. Add your API key
Create a `.env` file in the project root:
```
GEMINI_API_KEY=your_api_key_here
```

### 4. Run the app
```bash
streamlit run humaniser_app.py
```

The app will open in your browser at `http://localhost:8501`.

## Notes

- If `gemini-2.0-flash` isn't available on your API key, switch the Model dropdown to `gemini-1.5-flash`.
- Everything lives in a single Python file (`humaniser_app.py`) — UI styling is handled via embedded CSS through `st.markdown`.

## Acknowledgements

Built as a learning project with guidance from Ankita Singh mam, at KLE BCA College, Dharwad.

## License

This project is open source and available under the [MIT License](LICENSE).
