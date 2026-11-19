import sys
import os

from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

def main():
    load_dotenv()
    schema={
        "tittle":"golssaryEntry",
        "description":"one programming term expleand for the bignner ",
        "type":"object",
        "properties":{
            "term":{
                "type":"string",
                "description":"the programming term ",
            
            },
            "definition":{
                "type":"string",
                "definition":" a one sentance definition "
            }
        },
        "required":["term","definition"]
    }

    # here define the schema your response 

    print("i learn the structure output with the json formate ")
    print(f"required thing {schema["required"]}")

    # here you definde that if you have not api key then provide the error and modal are not persent 

    api_key=os.getenv("GEMINI_API_KEY","")
    modal_name=os.getenv("GEMINI_API_MODAL","gemini-3.5-flash-lite")

    if not api_key:
        print("you have not api key i the .env file ")

    if not modal_name:
        print("you have not modal name in the .env file please add the modal name ")


    modal=ChatGoogleGenerativeAI(model=modal_name , api_key=api_key)

    structure_output_modal=modal.with_structured_output(schema)

    entry=structure_output_modal.invoke("define the tupels for the bignner")

    print(f" result type ---> {type(schema).__name__} ")
    print(f"term ---> {entry["term"]}")
    print(f"definition ----> {entry["definition"]}")

if __name__=="__main__":
    main()
          
    

