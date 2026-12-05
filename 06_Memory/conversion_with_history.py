import sys
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

def main():
    """
    this scripts are the maintain the history how the store the human message 

    and the Ai message 
    
    """
    api_key=os.getenv("GEMINI_API_KEY")
    api_model=os.getenv("GEMINI_API_MODAL")
        
    if not api_key:
        sys.exit("You have the not api key in the dot env file ")
        
    if not api_model:
        sys.exit("You have the not gemini api model in the dot env file ")