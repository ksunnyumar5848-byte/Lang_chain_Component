import sys
import os
from langchain_core.messages import HumanMessage ,SystemMessage
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

def main():
    """
    this  methods are the help how many types of Message in the langchain 


    """
    human=[
        HumanMessage(content="What are the React and Expalin in the one sentance ")

    ]
    system=[
        SystemMessage(content="you are the Webdevloper in the modren Words ")
    ]

    api_key=os.getenv("GEMINI_API_KEY")
    api_model=os.getenv("GEMINI_API_MODEL")

    if not api_key:
        sys.exit("You have the not api key in the dot env file ")

    if not api_model:
        sys.exit("You have the not gemini api model in the dot env file ")

    model=ChatGoogleGenerativeAI(model=model, api_key=api_key, temperature=0)

    response=model.invoke([system,human])

    print(response.type, response.content)