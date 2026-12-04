import os
import sys
from langchain_core.prompts import ChatPromptTemplate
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

    

