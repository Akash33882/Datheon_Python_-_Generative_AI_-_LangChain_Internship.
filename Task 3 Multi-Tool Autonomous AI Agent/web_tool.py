
from langchain.tools import tool
from ddgs import DDGS


@tool
def web_search(query: str) -> str:
    """
    Search the web for recent facts and information.
    Returns search titles, snippets, and source URLs.
    """

    try:
        results = DDGS().text(
            query,
            max_results=5
        )

        if not results:
            return "No search results found."

        output = []

        for item in results:
            title = item.get("title", "No title")
            url = item.get("href", "")
            snippet = item.get("body", "")

            output.append(
                f"Title: {title}\n"
                f"URL: {url}\n"
                f"Summary: {snippet}"
            )

        return "\n\n".join(output)

    except Exception as error:
        return f"Web search failed: {error}"
