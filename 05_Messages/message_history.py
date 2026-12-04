import sys
import os
from langchain_core.messages import HumanMessage,SystemMessage,AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI

def main():
    """
      this methods are the help how to create the memory in the langchain and how 

      how to store the user message for the feature time 
    """
    History=[]

    system_message=SystemMessage(content="YOU are the Ai boat ")

    human_message=HumanMessage(content="whar are the java Feature ")

    ai_message=AIMessage(content="Java are the help the devlop the website and Build something BRO")

    History.append(system_message)
    History.append(human_message)
    History.append(ai_message)

    for message in History:
        print(f" message_content : {message.content} message_type : {message.type}")

    print("this is print all the information the history ")

if __name__=="__main__":
    main()

    
