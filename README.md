## Lab Report Analyzer

A small Python app that uses LangChain + Google Gemini to analyze lab reports and suggest simple diet guidance based on the values in the report.

### What it does

- Accepts pasted lab text or an uploaded `.txt` file
- Sends the report to Gemini through `langchain-google-genai`
- Summarizes abnormal values and gives practical diet suggestions
- Reminds the user to consult a doctor before making health decisions

### Tech Stack

- Python 3.13
- Streamlit
- LangChain
- Google Gemini API
- python-dotenv

### Setup

1. Install dependencies:

```powershell
uv sync
```

2. Create a `.env` file in the project root with your Google API key:

```env
GOOGLE_API_KEY=your_google_api_key_here
```

3. Run the Streamlit app:

```powershell
uv run streamlit run Streamlit_app/app.py
```

### Notebook Usage

If you want to experiment in Jupyter Notebook, the project also includes notebook support. Use the same `.env` file and import:

```python
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
```

### Project Structure

- `Streamlit_app/app.py` - Streamlit UI for report analysis
- `llm_call/` - Notebook files and sample lab report text
- `pyproject.toml` - Project dependencies

### Notes

- Do not commit `.env` to GitHub.
- Use a model you have access to, such as `gemini-2.5-flash`, if preview models fail.
