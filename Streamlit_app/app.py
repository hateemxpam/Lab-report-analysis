from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI


APP_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = APP_DIR.parent
ENV_PATH = PROJECT_ROOT / ".env"


SYSTEM_PROMPT = """
You are a helpful nutrition assistant.
Given a patient's lab report, identify which values are outside the normal range,
briefly explain what that might indicate, and suggest a simple diet plan to help
improve those specific values.

Keep it practical and easy to follow. Always remind the user to consult a doctor
before making major changes. First, refine the extracted file into normal, high,
mid, or low values for your own analysis.
""".strip()


def load_api_key() -> None:
	load_dotenv(ENV_PATH)


def build_model() -> ChatGoogleGenerativeAI:
	return ChatGoogleGenerativeAI(
		model="gemini-2.5-flash",
		temperature=0.2,
	)


def analyze_report(report_text: str) -> str:
	model = build_model()
	response = model.invoke(
		[
			("system", SYSTEM_PROMPT),
			(
				"human",
				f"Here is the lab report:\n\n{report_text}\n\nPlease analyze it and suggest a diet plan.",
			),
		]
	)
	return response.content


def main() -> None:
	st.set_page_config(
		page_title="Lab Report Analyzer",
		page_icon="🧪",
		layout="wide",
	)

	load_api_key()

	st.title("Lab Report Analyzer")
	st.write(
		"Paste a lab report or upload a `.txt` file. The app sends the text to Gemini and returns a simple nutrition-focused summary."
	)

	with st.expander("How this app works", expanded=True):
		st.markdown(
			"""
			1. `load_dotenv()` reads your API key from the project `.env` file.
			2. `ChatGoogleGenerativeAI` creates the Gemini model client.
			3. The report text is sent to the model when you click the button.
			4. The final answer is read from `response.content` and shown on the page.
			"""
		)

	col_left, col_right = st.columns(2)

	with col_left:
		uploaded_file = st.file_uploader("Upload a text report", type=["txt"])

	with col_right:
		st.caption(f"Loading `.env` from: {ENV_PATH}")

	pasted_report = st.text_area(
		"Or paste the lab report here",
		height=320,
		placeholder="Paste the full blood work or lab report text here...",
	)

	report_text = pasted_report.strip()
	if uploaded_file is not None:
		uploaded_text = uploaded_file.read().decode("utf-8", errors="ignore").strip()
		if not report_text:
			report_text = uploaded_text

	if st.button("Analyze report", type="primary"):
		if not report_text:
			st.error("Please paste a report or upload a .txt file first.")
			return

		try:
			with st.spinner("Analyzing report..."):
				answer = analyze_report(report_text)
			st.subheader("Analysis")
			st.write(answer)
		except Exception as error:
			st.error(f"Analysis failed: {error}")


if __name__ == "__main__":
	main()
