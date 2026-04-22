from typing import Literal
from deepagents import create_deep_agent
from tavily import TavilyClient
from dotenv import load_dotenv
import os
import prompts

load_dotenv()
tavily_client = TavilyClient(api_key=os.environ["TAVILY_API_KEY"])

def internet_search(
    query: str,
    max_results: int = 5,
    topic: Literal["general", "news", "finance"] = "general",
    include_raw_content: bool = False,
):
    """Run a web search"""
    return tavily_client.search(query, max_results=max_results, include_raw_content=include_raw_content, topic=topic,)

search_agent = create_deep_agent(
    model="ollama:devstral-small-2:latest",
    tools=[internet_search],
    system_prompt=prompts.search_prompt,
)