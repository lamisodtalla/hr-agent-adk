from google.adk.agents import Agent
import csv
from pathlib import Path


def read_csv_file(filename: str) -> list:
    """Read a CSV file from the my_agent folder."""
    file_path = Path(__file__).parent / filename

    with open(file_path, "r", encoding="utf-8") as file:
        return list(csv.reader(file))

root_agent = Agent(
    name="HR_Agent",
    model="gemini-flash-latest",
    description="An agent that can read CSV files and answer questions about the data.",
    instruction=(
        "You are an HR assistant. "
        "You can read candidate CSV files and answer questions about candidates."
    ),
    tools=[read_csv_file],
)
print(f"Agent '{root_agent.name}' defined.")
