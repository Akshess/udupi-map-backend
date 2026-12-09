
import os

from tavily import TavilyClient
from firecrawl import Firecrawl
from langchain_core.tools import tool


tavily = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

firecrawl = Firecrawl(
    api_key=os.getenv("FIRECRAWL_API_KEY")
)


@tool
def tavily_search(query: str) -> str:
    """Search the web for current information."""
    response = tavily.search(
        query=query,
        max_results=5
    )
    return str(response["results"])


@tool
def firecrawl_scrape(url: str) -> str:
    """Extract detailed content from a webpage."""

    result = firecrawl.scrape(
        url,
        formats=["markdown"]
    )

    return result.markdown or "No content found."


@tool
def firecrawl_search(query: str) -> str:
    """Search the web and return relevant pages."""

    result = firecrawl.search(
        query,
        limit=5
    )

    return str(result)
