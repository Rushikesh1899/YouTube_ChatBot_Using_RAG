from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
import requests

load_dotenv()

#tool creation

@tool
def multiply(a:int, b:int) -> int:
    """Given 2 numbers a and b this tool returns their product"""
    return a * b

# print(multiply.invoke({"a": 4, "b": 5}))

@tool
def addition(a:int, b:int) -> int:
    """Given 2 numbers a and b this tool returns their sum"""
    return a + b
#tool bind

llm = ChatOpenAI(model="gpt-5.5")

llm_with_tools = llm.bind_tools([multiply, addition])


query = HumanMessage(content="can you multiply 3 and 10?")
messages = [query]
#tool calling
result = llm_with_tools.invoke(messages)
# result2 =llm_with_tools.invoke("can you add 4 and 5?")
# messages.append(result)
print(result)
# print(result.tool_calls[0]["args"])

#tool execution

# tool_result = multiply.invoke(result.tool_calls[0])
# print(tool_result)
# messages.append(tool_result)
# print(messages)

# print(llm_with_tools.invoke(messages))



