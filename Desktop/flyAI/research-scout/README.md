# 🔎 Research Scout

Research Scout is an AI-powered research agent that automatically searches for the latest developments in **backend and API engineering**, analyzes the search results using an LLM, and generates a concise research brief.

The project demonstrates a simple but practical **AI Agent workflow** where an agent understands a research task, uses an external search tool, processes live information, and generates a useful result for the user.

---

## 🚀 How It Works

```text
USER REQUEST
     ↓
RESEARCH SCOUT AGENT
     ↓
UNDERSTANDS THE TASK
     ↓
EXA SEARCH TOOL
     ↓
SEARCHES LIVE WEB DATA
     ↓
RETRIEVES SEARCH RESULTS
     ↓
GEMINI
     ↓
ANALYZES & FILTERS RESULTS
     ↓
GENERATES RESEARCH BRIEF
     ↓
USER RECEIVES RESULT
```

---

## 🎯 Project Objective

The goal of Research Scout is to automatically find and summarize relevant developments in backend and API engineering without requiring the user to manually search through multiple sources.

The agent focuses specifically on:

* FastAPI
* Flask
* PostgreSQL
* Supabase
* Authentication patterns
* API engineering and tooling
* LLMs used as backend components

It excludes:

* General AI news
* General machine learning research
* AI news without meaningful backend/API engineering relevance

---

## 🧠 AI Agent Architecture

Research Scout follows a tool-using AI agent architecture.

### 1. User Request

The user asks the Research Scout to find relevant backend/API engineering developments.

### 2. Agent

The Research Scout acts as the agent responsible for completing the research task.

### 3. Tool Usage

The agent uses **Exa** to search for current information from the web.

### 4. Information Processing

The retrieved search results are passed to **Google Gemini**, which analyzes the information according to the project's research criteria.

### 5. Result Generation

Gemini selects up to five genuinely relevant developments and creates a concise research brief.

### 6. User Output

The final research brief is displayed in the terminal.

---

## 🛠️ Technologies Used

| Technology       | Purpose                         |
| ---------------- | ------------------------------- |
| Python           | Main programming language       |
| Exa              | Live web/search tool            |
| Google Gemini    | AI analysis and summarization   |
| python-dotenv    | Environment variable management |
| Google GenAI SDK | Gemini API integration          |

---

## 📁 Project Structure

```text
research-scout/
│
└── app/
    ├── run_scout.py
    ├── exaclient.py
    ├── claude_client.py
    └── .env
```

### `run_scout.py`

The main entry point of the application.

It:

1. Starts Research Scout
2. Calls the Exa search function
3. Retrieves search results
4. Sends the results to the AI client
5. Prints the generated research brief

### `exaclient.py`

Handles communication with Exa and performs the backend/API engineering search.

### `claude_client.py`

Despite its filename, this module now handles the **Gemini API**.

It:

1. Loads the Gemini API key
2. Converts search results into structured information
3. Builds the research prompt
4. Sends the prompt to Gemini
5. Returns the generated research brief

> The filename can be renamed to `gemini_client.py` in a future cleanup to better reflect its current purpose.

### `.env`

Stores API credentials securely.

Example:

```text
GEMINI_API_KEY=your_gemini_api_key
EXA_API_KEY=your_exa_api_key
```

**Never commit your `.env` file or API keys to GitHub.**

---

## ⚙️ Requirements

Before running the project, make sure you have:

* Python 3.10+
* An Exa API key
* A Google Gemini API key
* Internet connection

---

## 📦 Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd research-scout
```

### 2. Create a virtual environment

Windows:

```powershell
python -m venv .venv
```

### 3. Activate the virtual environment

```powershell
.venv\Scripts\activate
```

### 4. Install dependencies

```powershell
pip install -U google-genai python-dotenv
```

If your project has a `requirements.txt` file, you can instead run:

```powershell
pip install -r requirements.txt
```

---

## 🔐 Environment Variables

Create a `.env` file in the appropriate project directory and add your API keys:

```text
GEMINI_API_KEY=your_gemini_api_key
EXA_API_KEY=your_exa_api_key
```

Replace the placeholder values with your actual API keys.

Do not share your API keys publicly.

---

## ▶️ Running the Project

Make sure the virtual environment is activated.

Navigate to the application directory:

```powershell
cd app
```

Then run:

```powershell
python run_scout.py
```

You should see something similar to:

```text
Research Scout starting...

Searching Exa...
Found 10 search results.

Sending results to Gemini...

================================================================================
RESEARCH SCOUT DRAFT
================================================================================

[Generated research brief]
```

---

## 📊 Example Output

The agent is instructed to select no more than five relevant developments.

Each selected development contains:

```text
1. Headline

2. Why it matters to backend/API engineers

3. Source URL
```

The agent is also instructed not to invent information, sources, or URLs.

---

## 🔄 Agent Workflow

The complete workflow can be summarized as:

```text
                 ┌─────────────────┐
                 │   User Request  │
                 └────────┬────────┘
                          ↓
                 ┌─────────────────┐
                 │ Research Scout  │
                 │     Agent       │
                 └────────┬────────┘
                          ↓
                 ┌─────────────────┐
                 │   Exa Search    │
                 │      Tool       │
                 └────────┬────────┘
                          ↓
                 ┌─────────────────┐
                 │ Search Results  │
                 └────────┬────────┘
                          ↓
                 ┌─────────────────┐
                 │ Google Gemini   │
                 │    Analysis     │
                 └────────┬────────┘
                          ↓
                 ┌─────────────────┐
                 │ Research Brief  │
                 └────────┬────────┘
                          ↓
                 ┌─────────────────┐
                 │      User       │
                 └─────────────────┘
```

---

## ✨ Key Features

* 🔎 Live web research
* 🤖 AI-powered analysis
* 🎯 Backend/API-focused research
* 🧹 Filters irrelevant information
* 📝 Generates concise research briefs
* 🔗 Preserves source URLs
* 🚫 Avoids invented sources and information
* 🔐 Uses environment variables for API keys
* 🐍 Built with Python

---

## 🧪 Error Handling

The project checks whether the required API key is available before making the Gemini request.

For example:

```python
if not api_key:
    raise RuntimeError("GEMINI_API_KEY is not set")
```

This prevents the application from attempting to make an API request without the required credentials.

---

## 🔮 Future Improvements

Possible future improvements include:

* Add a web-based user interface
* Save generated research briefs as Markdown or PDF
* Automatically run the agent weekly
* Add email delivery
* Store previous research results
* Add more research categories
* Allow users to customize the research topic
* Add source ranking
* Add duplicate-news detection
* Add a database for research history
* Deploy the agent to a cloud platform

---

## 🎓 Learning Objectives

This project demonstrates several important concepts in modern AI application development:

* AI agents
* LLM integration
* Tool calling
* Live web research
* Prompt engineering
* API integration
* Environment variables
* Python virtual environments
* Information filtering
* Automated research workflows

---

## 👩‍💻 Project Concept

Research Scout demonstrates how an AI agent can combine an **LLM with external tools** to perform a task that requires information beyond the model's built-in knowledge.

Instead of simply asking an AI model to generate information, the system first obtains live research through Exa and then uses Gemini to analyze that information.

This makes the workflow:

**Search → Retrieve → Analyze → Filter → Generate → Deliver**

---

## 📄 License

This project is intended for educational and development purposes.

Add an appropriate open-source license here if you plan to publish the project publicly.
