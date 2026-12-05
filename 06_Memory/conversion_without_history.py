import os
import sys
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
from langchain_core.output_parsers import StrOutputParser

def main():
    load_dotenv()
    """
      you can send the msg into the llm , llm your message are not store in the history 

      you can send the msg llm this example are without history 
      this scripts are not maitend the history 
    """
    api_key=os.getenv("GEMINI_API_KEY")
    api_model=os.getenv("GEMINI_API_MODAL")
    
    if not api_key:
        sys.exit("You have the not api key in the dot env file ")
    
    if not api_model:
        sys.exit("You have the not gemini api model in the dot env file ")

    model=ChatGoogleGenerativeAI(model=api_model,api_key=api_key, temperature=0)

    first=[HumanMessage(content="hi my name is sunny kumar ")]

    seconds=[HumanMessage(content="hi bro what is my name bro ")]


    print("print the all information with the llm infarancing ")

    response1=model.invoke(first)

    response_2=model.invoke(seconds)

    parser=StrOutputParser()

    print(f"============ send message into the llm  : {first[0].content}")
    

    print(f"According to my msg llm send the response  :{parser.invoke(response1)} ")

    print(f"================= send  seconds into the  llm:  {seconds[0].content}")

    print(f"llm response my ask question {parser.invoke(response_2)}")

    

if __name__=="__main__":
    main()
    