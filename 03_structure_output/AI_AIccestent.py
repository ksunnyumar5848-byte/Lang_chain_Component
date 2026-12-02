import os
import sys
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel ,ValidationError ,Field
from typing import Literal
from dotenv import load_dotenv
class concept(BaseModel):
    topic:str=Field(description="Java programming language")
    difficulty:Literal["Midium","Advance","Biggnear"]=Field(description="why java are the best Language ")
    Summary:str=Field(description="this knowladge are the help full ")

def main():
    """
    this methods are the difine the structure the schema and ans the question 
    for this schema llm are not hanluseniate 
    """
    load_dotenv()
    api_key=os.getenv("GEMINI_API_KEY")
    model=os.getenv("GEMINI_API_MODAL")

    if not api_key:
        sys.exit("you have the not api key ")
    if not model:
        sys.exit("you hava the not api model ")

    model=ChatGoogleGenerativeAI(api_key=api_key, temperature=0, model=model)

    structure_output=model.with_structured_output(concept)

    response=structure_output.invoke("what are the variable in the java ")


    print(f" Topic : {response.topic} ")
    print(f"Summary : {response.summary}")


if __name__=="__main__":
    main()



