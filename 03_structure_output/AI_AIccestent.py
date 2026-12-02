import os
import sys
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel ,ValidationError ,Field
from typing import Literal
class concept(BaseModel):
    topic:str=Field(description="Java programming language")
    difficulty:Literal["Midium","Advance","Biggnear"]=Field(description="why java are the best Language ")
    Summary:str=Field(description="this knowladge are the help full ")

def main():
    """
    this methods are the difine the structure the schema and ans the question 
    for this schema llm are not hanluseniate 
    """
    


