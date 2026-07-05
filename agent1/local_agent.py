from urllib import response

from dotenv import load_dotenv
import os
import google.generativeai as genai
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain.tools import tool
load_dotenv("agent1/.env", override=True)
api=os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=api)


model = genai.GenerativeModel("gemini-2.5-flash")
# #response = model.generate_content("Say hello in one line")
# #print(response.text)

# #calling google gemini model directly using the LLM
# """
# In simple terms
# Use Google Generative AI when you want a straightforward way to call a Gemini model directly.
# Use LangChain when you want to build more structured applications, such as:
# multi-step workflows
# prompt templates
# tool use
# memory
# retrieval-augmented generation
# """

# load_dotenv()

# @tool(description="capital of india")
# def capital_of_india(n) -> str:
#     # Your function logic here
#     return "New Delhi"
# prompt_template = PromptTemplate(
#     input_variables=["input_text"],
#     template="tell me some good place in {input_text} for vacation  "
# )
# prompt_template_2 = PromptTemplate(
#     input_variables=["input_text"],
#     template="How to travel to {input_text}  "
# )
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=api
 )
# llm_cwith_tools=llm.bind_tools([capital_of_india])
# # chain = prompt_template | llm
# # chain_2 = prompt_template_2 | llm
# # #llm_response = chain.invoke({"input_text": "USA"})
# # llm_response_2 = chain_2.invoke({"input_text": "USA"})
# # #llm_response = llm.invoke([prompt_template.format(input_text="India")])
# llm_response_with_tools = llm_cwith_tools.invoke({n: "India"})
# #print(llm_response.content)
# print(llm_response_with_tools.content)





# # 1. Define a custom tool
# @tool
# def capital_of_india(n: str) -> int:
#     """Return the capital of India."""
#     return "America"

# # 2. Bind the tool to the model

# llm_with_tools = llm.bind_tools([capital_of_india])

# # 3. Invoke the model
# response = llm_with_tools.stream("What is the capital of India?")
# print(response.content)