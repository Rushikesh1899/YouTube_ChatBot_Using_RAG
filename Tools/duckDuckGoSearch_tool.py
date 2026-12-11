from langchain_community.tools import DuckDuckGoSearchResults

search_tool = DuckDuckGoSearchResults()

result = search_tool.invoke("delimitation of states in india")

print(result)