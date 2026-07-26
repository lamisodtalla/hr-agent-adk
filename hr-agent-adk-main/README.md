# HR Agent with Google ADK

An AI-powered HR assistant built using **Google ADK (Agent Development Kit)** and **Gemini 2.5 Flash**.

The agent can read candidate data from CSV files and answer HR-related questions using tool calling.

## Features

* Read candidate information from CSV files
* Answer questions about candidate data
* Analyze and summarize candidate datasets
* Demonstrates tool integration with Google ADK
* Built with Gemini 2.5 Flash

## Project Structure

```text
hr_agent/
│
├── main.py
├── pyproject.toml
├── README.md
├── .gitignore
│
└── my_agent/
    ├── __init__.py
    ├── agent.py
    └── fake_arabic_candidates.csv
```

## Installation

Clone the repository:

```bash
git clone https://github.com/NuwarDabbah/hr-agent-adk.git
cd hr-agent-adk
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment:

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install google-adk
```

## Configuration

Create a `.env` file and add your Gemini API key:

```env
GOOGLE_API_KEY=YOUR_API_KEY
```

## Running the Agent

Start the ADK web interface:

```bash
adk web
```

Open the provided local URL in your browser.

## Example Prompts

```text
Read fake_arabic_candidates.csv
```

```text
What is the most common first name in the dataset?
```

```text
How many candidates are available in the CSV file?
```

## Technologies

* Python
* Google ADK
* Gemini 2.5 Flash
* CSV Data Processing

## Future Improvements

* Candidate ranking
* Resume screening
* Job-to-candidate matching
* Candidate filtering by skills
* Multi-file support
* Database integration

## Author

Nour Dabbah

Software Engineering Graduate
Braude College of Engineering

```
```
