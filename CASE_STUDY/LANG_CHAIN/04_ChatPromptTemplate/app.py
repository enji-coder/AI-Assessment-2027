"""
4) ChatPromptTemplate

Create an AI Career Advisor using ChatPromptTemplate. 

Define a System Message that
establishes the AI's role and a Human Message that accepts the user's career-related question.
"""
import os 
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

# (1) load dotenv and fetch google key 
load_dotenv() 

if not os.getenv("GOOGLE_API_KEY"):
    raise ValueError("key not found")

# (2) Gemini model initlization 
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")


# (3) generate ChatPromptTemplate 
prompt = ChatPromptTemplate.from_messages([
    ("system","you are an experience AI Career advisor."),
    ("human","{question}")
])

# (4) Accept question from user 

while True:
    user_question = input("Enter your question : ").strip() 

    if not user_question:
        print("please enter valid question")
        continue

    elif user_question.lower() in ("exit", "quit"):
        print("Goodbye!")
        break

    else:
        final_messages = prompt.format_messages(question = user_question)

        try:
            response = llm.invoke(final_messages) 
            print(response.text)
        except Exception as e:
            print(f"Error : {e}")



