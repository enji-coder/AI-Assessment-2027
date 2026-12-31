what is prompt template ? 
-----------------------------------------------------------
    prompt template is simply a reusable fill in the blank instruction that we can send to LLM 

    e.g.  Think of a birthday invitation card 

    "Dear {name} , you are invited to {event} on {date}"

  so, in this message value for each person change 

  prompt template works the exact same way for AI Prompts. 

-----------------------------------------------------------
PromptTemplate in langchain insted of normal python strings 

    - reusable & clean 
    - validation : it raises a clear error if we forget to  pass a required variable
    - easy chaining with LangChain models using pipes 
    (prompt | llm) or .format(...) / .invoke(...)

-----------------------------------------------------------
what is prompt | llm 

| symbol is called a pipe. 

    input -> prompt | llm -> AI answer 

 when we write 

    chain = prompt | llm 

 first pass the input though prompt (fill placeholders)
  then automatically pass result in llm 

  | only connect steps does not call AI 

  we have to explicit call chain.invoke() 

------------------------------------------------------
without (|) 

final_prompt = prompt.invoke(
    {
        "jobrole" : "python",
        "experience" : "2"
    }
)

response = llm.invoke(final_prompt)
print(response.text)

------------------------------------------------------
with (|)

chain = prompt | llm 

resonse = chain.invoke({
      "jobrole" : "python",
      "experience" : "2"
})

print(response.text)
