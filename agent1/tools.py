from dotenv import load_dotenv
import os
import google.generativeai as genai
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain.tools import tool
from langchain.agents import create_agent
load_dotenv("agent1/.env", override=True)
api=os.getenv("GOOGLE_API_KEY")

prompt_template = PromptTemplate(
    input_variables=["input_text"],
    template="tell me some good place in {input_text} for vacation  "
)
model="gemini-2.5-flash"
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=api
)
@tool(description="Converts USD to INR")
def currency_conversion_calculator(n) -> str:
    # Your function logic here
    return n * 98.5

tools = [currency_conversion_calculator]
#crete agent wil ask for GCp project id and location to run the agents
agn=create_agent(model,tools, system_prompt="You are a helpful assistant that can convert USD to INR using the Currency Conversion Calculator tool.")

response = agn.run({"messages": [{"role": "user", "content": "convert 100 USD to INR"}]})

print(response)