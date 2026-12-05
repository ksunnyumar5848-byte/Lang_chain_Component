import os
import sys
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

def main():
    """
      you can send the msg into the llm , llm your message are not store in the history 

      you can send the msg llm this example are without history 
    """
    api_key=os.getenv("GEMINI_API_KEY")
    api_model=os.getenv("GEMINI_API_MODEL")
    
    if not api_key:
        sys.exit("You have the not api key in the dot env file ")
    
    if not api_model:
        sys.exit("You have the not gemini api model in the dot env file ")