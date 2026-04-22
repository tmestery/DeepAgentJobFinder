from typing import Literal
from deepagents import create_deep_agent
import os
import prompts

score_agent = create_deep_agent(
    model="ollama:devstral-small-2:latest",
    tools=[],
    system_prompt=prompts.score_prompt,
)