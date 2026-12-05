import sys
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate ,MessagesPlaceholder
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables import RunnableWithMessageHistory

def main():
    load_dotenv()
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

    model=ChatGoogleGenerativeAI(api_key=api_key, model=api_model, temperature=0)

    prompt=ChatPromptTemplate.from_messages([
        ("system","you are the chatbot maintain the conversion history the user "),
        MessagesPlaceholder("history"),
        ("human","User ask :{question}"),
        
        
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
        chain,
        chatHistory, 
        input_messages_key="question",
        history_messages_key="history"

    )

    config={"configurable": {"session_id":"unique_name"}}

    print("Converison with the history ")

    first=with_history.invoke({"question":"hi my name is sunny "},config=config)

    seconds=with_history.invoke({"question":"what is my name bro"},config=config)


    stored=chatHistory("unique_name").messages

    for message in stored:
        print(f"messagetype {message.type}  , message_content: {message.content}")

    print(first)
    print(seconds)

if __name__=="__main__":
    main()



    

