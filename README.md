# AI HR Agent – Candidate Screening Assistant

An AI-powered HR assistant built with **Python**, **Google Agent Development Kit (ADK)**, and **Gemini AI**.

The agent helps recruiters analyze candidate information stored in a CSV dataset and answer recruitment-related questions using AI Tool Calling.

---

## Project Goal

The goal of this project is to demonstrate how AI Agents can automate candidate screening and assist recruiters during the hiring process.

The agent retrieves candidate information from a structured CSV file and responds to recruiter questions in natural language.

---

## Key Features

- Read candidate information from a CSV dataset.
- Answer recruiter questions using Gemini AI.
- Retrieve candidate details through AI Tool Calling.
- Process structured candidate data.
- Support natural language interaction through Google ADK.
- Local deployment using the ADK Web UI.

---

## Technologies

- Python
- Google Agent Development Kit (ADK)
- Gemini AI
- AI Tool Calling
- CSV Processing
- Git
- GitHub

---

## Agent Tool

### `read_csv_file`

Reads the candidate dataset and returns structured candidate information for the AI Agent.

---

## System Workflow

```text
Recruiter asks a question
            |
            v
      Gemini AI Agent
            |
            v
     read_csv_file()
            |
            v
 candidate_dataset.csv
            |
            v
 Agent analyzes candidates
            |
            v
Natural language response
```

---

## Project Structure

```text
hr-agent-adk/
│
├── hr_agent/
│   ├── __init__.py
│   ├── agent.py
│   └── .env
│
├── fake_arabic_candidates.csv
├── README.md
├── pyproject.toml
└── .gitignore
```

---

## Installation

### Clone the repository

```bash
git clone https://github.com/lamisodtalla/hr-agent-adk.git
```

### Create a virtual environment

```bash
python -m venv .venv
```

### Activate the virtual environment

```powershell
.venv\Scripts\Activate.ps1
```

### Install dependencies

```bash
pip install google-adk python-dotenv
```

### Configure the API Key

Create a `.env` file inside the project directory:

```env
GOOGLE_GENAI_USE_VERTEXAI=FALSE
GOOGLE_API_KEY=YOUR_API_KEY
```

### Run the project

```bash
adk web
```

Open:

```text
http://127.0.0.1:8000
```

---

## Example Usage

### Recruiter

```text
Show me candidates with Python experience.
```

### Agent

```text
The dataset contains several candidates with Python experience.
Here are the matching candidates and their relevant skills...
```

---

## Skills Demonstrated

- AI Agent Development
- Google ADK
- Gemini AI Integration
- AI Tool Calling
- CSV Data Processing
- Python
- Git & GitHub

---

## Future Improvements

- Rank candidates according to job requirements.
- Add CV PDF parsing.
- Integrate a database instead of CSV.
- Support multiple recruitment pipelines.
- Generate interview recommendations automatically.

---

## Author

**Lamis Odtalla**

Information Systems Engineering Student

GitHub: https://github.com/lamisodtalla
