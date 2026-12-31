"""
3) PromptTemplate 

Create a PromptTemplate for an AI Interview Question Generator. The user should provide a job role and experience level, and the LLM should generate 5 relevant interview questions.
"""

import os 
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

# (1) load env file and check api 

load_dotenv() 

if not os.getenv("GOOGLE_API_KEY"):
    raise ValueError("Key not found !")

# (2) initiate llm model 
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite",
                            temperature=0.7)


# (3) prompt template 
prompt = PromptTemplate.from_template(
        "you are an AI interview question generator"
        "\n generate 5 relevant interview question for the following candidate :"
        "\n job role : {job_role}"
        "\n experience level : {experience_level}"
        "\n return each question with proper number like 1. 2.. "
)

# (4) Dynamic inputs 
job_roles = input("Enter your job role :").strip() 
experience_level = input("Enter experience level (e.g. fresher , 2 years experience, senior) : ").strip() 

if not job_roles or not experience_level:
    print("please enter both job role and experience level")

else:
    final_prompt = prompt.format(job_role = job_roles,experience_level = experience_level)

    try:
        response = llm.invoke(final_prompt)
        print("------------ INTERVIEW QUESTION -------------------")
        print(response.text)

    except Exception as e:
        print(f"Error {e}")
