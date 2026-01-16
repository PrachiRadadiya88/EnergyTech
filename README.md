# arXiv Energy Tech Research Summary

A robust Python tool designed to scout for recent innovations in the "Energy Tech Research Summary" domain. It automates the process of fetching research papers from the arXiv API and leveraging Large Language Models (LLMs) to generate concise, insight-driven summaries.

## 🌟 Key Features

- **Automated Scouting**: Queries the arXiv API for the latest papers on topics like "energy technology", "renewables", and "battery storage".
- **Smart Filtering**: Fetches metadata including Title, Abstract, Authors, Publication Date, and PDF Links.
- **AI-Powered Insights**: Uses OpenAI's GPT models to summarize technical abstracts into 2-3 sentence insights (Mock mode available for free testing).
- **Flexible Output**: Generates a formatted Markdown report (`report.md`) and a raw JSON data file (`report.json`).
- **Configurable**: Easy management of API keys and settings via `config.py`.

## ⚙️ Prerequisites

- Python 3.8+
- An OpenAI API Key (optional, for AI summaries)

## 🚀 Installation & Setup

1. **Clone/Download the Repository**
   Ensure you have all the source files (`scout.py`, `arxiv_client.py`, `llm_client.py`, `config.py`, `requirements.txt`).

2. **Install Dependencies**
   Run the following command to install required libraries.
   *Note: We strictly pin `httpx<0.28` to ensure compatibility with the `openai` client.*
   ```bash
   pip install -r requirements.txt
   ```

3. **Configuration (API Key)**
   To use real AI summarization, you need to configure your OpenAI API Key.
   
   **Option A: Environment Variable (Recommended)**
   Create a `.env` file in the project root:
   ```env
   OPENAI_API_KEY=sk-your-api-key-here
   ```
   
   **Option B: Direct Configuration**
   Edit `config.py`:
   ```python
   # config.py
   OPENAI_API_KEY = "sk-your-api-key-here"
   ```

## 📖 Usage Guide

The main entry point is `scout.py`. You can control its behavior using command-line arguments.

### 1. Test Run (Mock Mode)
Use this mode to test the script without using any API credits. It fetches real papers but generates dummy summaries.
```bash
python scout.py --provider mock --limit 3
```

### 2. Real AI Summarization
Run with OpenAI to get actual summaries of the abstracts.
```bash
python scout.py --provider openai --limit 5
```

### 3. Custom Search Queries
You can override the default search query to find papers on specific topics. The default search query is set to "machine learning advancements" OR "quantum computing innovations".
```bash
# Example: Search for "Solid State Batteries"
python scout.py --query 'all:"solid state battery"' --limit 5

# Example: Search for "Cloud Computing"
python scout.py --query 'all:"cloud computing"' --output cloud_report.md
```

## 📂 Project Structure

- **`scout.py`**: The main orchestrator. Handles CLI arguments, calls the fetcher, invokes the LLM, and builds the report.
- **`arxiv_client.py`**: Interacts with the arXiv API to search and parse XML results.
- **`llm_client.py`**: Contains the `OpenAILLMClient` and `MockLLMClient` classes for summarization logic.
- **`config.py`**: Central configuration file for URLs, constants, and API keys.
- **`requirements.txt`**: List of Python dependencies.

## ❓ Troubleshooting

**Error: `TypeError: Client.__init__() got an unexpected keyword argument 'proxies'`**
- **Cause**: This is due to a version mismatch between `openai` and `httpx`.
- **Solution**: Re-install dependencies using the provided requirements file, which forces `httpx<0.28`:
  ```bash
  pip install -r requirements.txt --force-reinstall
  ```