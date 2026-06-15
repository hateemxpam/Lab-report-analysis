
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI


load_dotenv()                                    # loads .env vars into environment

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
response = llm.invoke("What is New delhi capital city")


def main():
    print(response.content)
if __name__ == "__main__":
    main()
