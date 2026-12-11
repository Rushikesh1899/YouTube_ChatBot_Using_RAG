from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langchain_core.tools import InjectedToolArg
from typing import Annotated
import requests
import json

#tool Create

load_dotenv()


@tool
def get_conversion_factor(base_currancy: str, target_currancy: str) -> float:
    """This function fetches the currancy conversion factor between a given base currancy and a target currancy"""

    url = f"https://v6.exchangerate-api.com/v6/2ef20f87d82aad44cac35547/pair/{base_currancy}/{target_currancy}"
    response = requests.get(url)
    return response.json()

#why we use Annotated and InjectedToolArg because we are telling to LLM that do not
# try to fill arguments, i The developer/runtime will inject this value after the running earlier tools.

@tool
def convert(base_currancy: int, conversion_rate: float) -> float:
    """given a currancy conversion rate this function calculates the target currnacy value from the given base currancy value"""

    return base_currancy * conversion_rate

llm = ChatOpenAI(model="gpt-5.5")
# print(get_conversion_factor.invoke({"base_currancy": "USD", "target_currancy": "INR"}))
# print(convert.invoke({"base_currancy": 10, "conversion_rate": 92.8376}))
tools = [get_conversion_factor, convert]
llm_with_tools = llm.bind_tools(tools)

messages = [HumanMessage("What is the USD to INR rate, and convert 10 USD to INR using both tools.")]

# print(messages)
ai_message = llm_with_tools.invoke(messages)

# print(ai_message.tool_calls)

rate = 0
tool_message1 = ""

if ai_message.tool_calls[0]["name"] == "get_conversion_factor":
    tool_message1 = get_conversion_factor.invoke(ai_message.tool_calls[0])
    # print(tool_message)
    #fetching conversion rate
    rate = json.loads(tool_message1.content)["conversion_rate"]
    messages.append(tool_message1)

print(ai_message.tool_calls)