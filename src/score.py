from typing import Literal
from deepagents import create_deep_agent
import os
import prompts

def write_markdown(content: str, filename: str = "job_report.md") -> str:
    """Write the job match report to a markdown file."""
    with open(filename, "w") as f:
        f.write(content)
    return f"Written to {filename}"

score_agent = create_deep_agent(
    model="ollama:devstral-small-2:latest",
    tools=[write_markdown],
    system_prompt=prompts.score_prompt,
)