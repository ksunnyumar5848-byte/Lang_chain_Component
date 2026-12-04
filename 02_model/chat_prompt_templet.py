import os
import sys
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

def main():
    load_dotenv()
    """
      chatPrompt template are the help how to how to create the prompt 

    """
    prompt=ChatPromptTemplate.from_messages([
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

    

    response=model.invoke(messages)

    parser=StrOutputParser()

    result=parser.invoke(response)

    print("======================Learn the Chat Prompt template =============")

    print(result)
    print("=======================================================================")
    print("==============without  structure output ====================================")
    print(response.content[0]["text"])
    

if __name__=="__main__":
      main()

