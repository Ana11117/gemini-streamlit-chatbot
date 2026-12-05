# 💬 Gemini Streamlit Chatbot

A multi-turn chatbot built with **Streamlit** and the **Google Gemini API** (`google-genai`). The full conversation is kept in Streamlit's session state and sent to the model on every turn, so the bot remembers earlier messages.

## Screenshots

| Home screen | Conversation |
|---|---|
| ![Home screen](screenshots/home.png) | ![Conversation](screenshots/chat.png) |

## Features

- Chat interface using Streamlit's built-in chat components
- Conversation memory stored in `st.session_state` (the whole history is sent with each request)
- Automatic retries with exponential backoff (1s, 2s, 4s, 8s, 16s) when Google's servers are busy
- Model fallback list: add more model names to `MODELS` and they are tried in order
- Sidebar button to clear the conversation
- API key loaded from a `.env` file, so no secrets are kept in the code

## Tech stack

- Python
- Streamlit
- Google Gemini API (`google-genai`)
- python-dotenv

## Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/Ana11117/gemini-streamlit-chatbot.git
   cd gemini-streamlit-chatbot
   ```

2. **Create and activate a virtual environment (optional but recommended)**

   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   source venv/bin/activate   # macOS / Linux
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Add your API key**

   Get a free key from [Google AI Studio](https://aistudio.google.com/apikey), then create a file named `.env` in the project folder:

   ```
   GEMINI_API_KEY=your_key_here
   ```

   > `.env` is listed in `.gitignore`, so your key will never be pushed to GitHub.

## Run

```bash
streamlit run app1.py
```

The app opens in your browser at `http://localhost:8501`.

## How it works

1. The user's message is appended to the conversation history.
2. The entire history is sent to Gemini with `generate_content`.
3. If the server is busy (5xx errors), the request is retried with increasing waits.
4. The model's reply is appended to the history and displayed.
5. If every attempt fails, the unanswered user message is removed so the history stays consistent.

## Project structure

```
.
├── app1.py            # Streamlit app
├── requirements.txt   # Python dependencies
├── .env.example       # Template for your API key (copy to .env)
└── .gitignore
```

## Notes

- The model name is set in the `MODELS` list at the top of `app1.py`. If a model isn't available for your key, replace it or add another one.

## Author

**Almas Banu D**
GitHub: [@Ana11117](https://github.com/Ana11117)
