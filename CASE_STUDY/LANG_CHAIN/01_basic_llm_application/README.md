step 1 : install all packages 

    # pip install -r requirements.txt 

step 2 : to check installed package list 

    # pip list 

step 3 : need to generate google gemini api key and add in 
    .env file 

    https://aistudio.google.com/apikey

step 4 : to check github untrack list status

    # git status -u 

    it ignore .env and .myenv 

step 5 : app.py 

    from dotenv import load_dotenv
        -> load_dotenv : to fetch env file records 
        
    from langchain_google_genai import ChatGoogleGenerativeAI 
        -> langchain connector which communicate with gemini 

    note : to solve import error 

            ctrl + shift + p 
            python interpreter 
            developer : reload window 

        and create pyrefly.toml 
        python-interpreter-path = ".myenv/Scripts/python.exe"

------------------------------------------------
pyrefly.toml : IDE (Antigravity / VS code) 
        python checker / assistant extension

    .toml : Tom's Obvious, Minimal Language