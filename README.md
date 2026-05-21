# AI Cold Email Generator

An AI-powered cold email generator that scrapes job postings from a careers page, extracts the role requirements, matches relevant portfolio links from a vector database, and drafts a personalized outreach email for a business development workflow.

## Overview

This project is built for a services-company use case: a business development executive can paste a job or careers-page URL, let the app analyze the job description, and generate a tailored cold email aligned with the client’s technical needs.

The workflow uses Groq as the LLM provider, LangChain for orchestration, WebBaseLoader for webpage ingestion, and ChromaDB to retrieve the most relevant portfolio links before generating the final email draft.

## Features

- Extracts job-post content directly from a careers-page URL.
- Parses job details into structured fields such as role, experience, skills, and description.
- Uses ChromaDB to retrieve relevant portfolio links based on the extracted skills.
- Generates personalized cold emails for outreach and lead generation workflows.
- Designed to be deployed as a Streamlit application.

## Tech Stack

| Layer | Tools |
|---|---|
| App framework | Streamlit |
| LLM | Groq, `langchain-groq` |
| Orchestration | LangChain |
| Web scraping / loading | `WebBaseLoader`, Beautiful Soup-compatible parsing |
| Vector database | ChromaDB |
| Data handling | Pandas |
| Config | `python-dotenv` for environment variables |

## Architecture Diagram
![img.png](imgs/architecture.png)

## Workflow

1. Enter the URL of a company careers page or job listing.
2. Load and extract the webpage content using LangChain’s web loader.
3. Convert the job post into structured JSON with role, experience, skills, and description fields.
4. Query the ChromaDB portfolio collection to find the most relevant project links.
5. Generate a personalized cold email that aligns service offerings with the target company’s needs.

## Project Structure

```text
ai-cold-email-generator-groq-langchain-chromadb/
├── app.py
├── requirements.txt
├── .env.example
├── README.md
├── my_portfolio.csv
├── chroma_db/
└── email_generator.ipynb
```

The current notebook demonstrates the core pipeline, while a deployable version should expose the same logic through a Streamlit entry script such as `app.py`.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/dipanshuparashar902/ai-cold-email-generator-groq-langchain-chromadb.git
cd ai-cold-email-generator-groq-langchain-chromadb
```

### 2. Create and activate a virtual environment

#### Windows PowerShell

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

#### Windows CMD

```bat
python -m venv venv
venv\Scripts\activate
```

#### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Do not commit the real `.env` file to GitHub; keep only `.env.example` in the repository.

## Run the App

For a Streamlit app setup, run:

```bash
streamlit run app.py
```

If the project is still in notebook form, migrate the notebook logic into `app.py` before deployment so the repository has a clean application entry point.

## Example Use Case

A company posts a software engineering role with a specific tech stack and hiring requirements. The app extracts those requirements, looks up matching portfolio projects, and drafts an outreach email from a services company representative offering relevant technical capabilities.

<img width="804" height="465" alt="em_home" src="https://github.com/user-attachments/assets/c497de66-fb50-4f70-89df-edcec4c466df" />

<img width="1816" height="833" alt="em2" src="https://github.com/user-attachments/assets/62c023f2-8271-4a65-bdb7-4905d41195b9" />

## Deployment Notes

- Add `GROQ_API_KEY` through your hosting platform’s secrets or environment variable settings instead of storing it in the repository.
- Keep `venv/`, `.env`, and local ChromaDB storage out of version control with `.gitignore`.
- Ensure `requirements.txt` includes all runtime dependencies such as `streamlit`, `langchain-community`, `beautifulsoup4`, and `chromadb` for successful deployment.

## Future Improvements

- Support multiple job boards and page formats.
- Add a richer Streamlit UI with editing controls for the generated email.
- Allow users to upload custom portfolios instead of relying on a static CSV source.
- Add email tone presets for different outreach styles.

## License

The project license should match the final license file included in the repository.




