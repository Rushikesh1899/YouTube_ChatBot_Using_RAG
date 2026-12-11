from langchain_core.tools import Tool, tool

#Step 1: Create a function

def multiply(a, b):
    """Multiply two numbers"""
    return a * b

#Step 2: add type hints to the function

def multiply(a: int, b: int) -> int:
    """"Multiply two numbers"""
    return a * b

@tool
def multiply(a:int, b:int) -> int:
    """Multiply two numbers"""
    return a * b

result = multiply.invoke({"a": 5, "b": 10})
print(result)
print(multiply.name)
print(multiply.description)
print(multiply.args)
print(multiply.args_schema.model_json_schema())
