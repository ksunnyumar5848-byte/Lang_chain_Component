import os
import sys
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

def main():
    """
      chatPrompt template are the help how to how to create the prompt 

    """
    prompt=ChatPromptTemplate.format_messages([
        ("system","You are the java Script Teuotor"),
        ("human","Explain in : {Question}")

    ])

    messages=prompt.format_messages(Question="What are the event loop")

    for message in messages:
        print(f" content type {message.type}  : message content : {message.content}")

    api_key=os.getenv("GEMINI_API_KEY")
    
    if not api_key:
            sys.exit("You have not the api in the dot env file ")
    
    api_model=os.getenv("GEMINI_API_MODAL")
    
    if not api_model:
            sys.exit("You have the not gemini api model in the dot env file ")
    
    model=ChatGoogleGenerativeAI(api_key=api_key,model=api_model, temperature=0)

