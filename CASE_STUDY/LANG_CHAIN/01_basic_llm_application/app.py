"""
Basic LLM Application

Create a Python application using LangChain and Gemini that accepts a user question and
generates an AI-based response. The application should take dynamic input from the user
instead of using a fixed prompt
"""
import os 

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# (1) load env file for api key 
load_dotenv() 

# check key exist or not 
if not os.getenv("GOOGLE_API_KEY"):
    raise ValueError("Google api key does not exists")

# (2) initlize llm model 

llm = ChatGoogleGenerativeAI(model="gemini-helium")


# (3) Dynamic question 
user_question = input("Ask a question : ").strip() 

if not user_question:
    print("please enter valid question")
else:
    
    # (4) llm response 
    response = llm.invoke(user_question)
    print("--------AI RESPONSE-------")
    print(response.text)

