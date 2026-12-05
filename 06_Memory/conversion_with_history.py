import sys
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatMessagePromptTemplate
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables import RunnableWithMessageHistory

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

    model=ChatGoogleGenerativeAI(api_key=api_key, api_model=api_model, temperature=0)

    prompt=ChatMessagePromptTemplate([
        ("human","User ask :{question}")
        ("system","you are the chatbot maintain the conversion history the user ")
    ])
    paresr=StrOutputParser()

    chain=prompt |model | paresr

    history={

    }

    def chatHistory(session_id):

        if session_id not in history:
            history[session_id]=InMemoryChatMessageHistory()
        return history[session_id]

    with_history=RunnableWithMessageHistory(
        chatHistory,
        chain,
        input_messages_key="question",
        history_messages_key="history"

    )

    

    

