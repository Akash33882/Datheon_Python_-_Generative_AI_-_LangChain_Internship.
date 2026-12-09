
from web_tool import web_search

print("Testing Web Search...\n")

result = web_search.invoke({
    "query": "Python programming official documentation"
})

print(result)
