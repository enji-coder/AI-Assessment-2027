"""
2) Chat Model Integration

Create a chatbot using LangChain Chat Models. The chatbot should accept user messages and
generate responses using Gemini. Configure model parameters such as temperature and model
name.
"""

import os 
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# (1) load os and check google_gemini key 
load_dotenv() 

if not os.getenv("GOOGLE_API_KEY"):
    raise ValueError("API key not found !")

# (2) initlize llm model 
llm = ChatGoogleGenerativeAI(model="gemini-helium",
                            temperature=0.7,
                            thinking_level="minimal"
                            )

"""
temperature : to set response creativity 
by default 0.7 

0.0 - 0.3 : focused , accurate (best for technical Q/A)
0.5 - 0.7 : balanced answers (best for general chatbot)
0.8 - 1.0+ : more creative more brainstorming answers
"""

# (3) chatbot loop

while True:
    user_message = input("You : ").strip() 

    if not user_message:
        print("Please enter valid message")
        continue
    
    if user_message.lower() in ("exit","quit"):
        print("THANK YOU FOR USING THIS CHATBOT")
        break

    try:
        response = llm.invoke(user_message)
        print("------------AI RESPONSE ------------")
        print(response.text)

    except Exception as e:
        print(f"Error : {e}")
        