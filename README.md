[README.md](https://github.com/user-attachments/files/25097552/README.md)
# Foundry AI

## Overview

Foundry AI is a Streamlit application that leverages various AI and Large Language Model (LLM) technologies to provide advanced AI-powered features. It is built using Python and integrates with multiple LLM providers.

## Features

*   **AI-Powered Agents**: Uses `crewai` to create and manage AI agents.
*   **Multi-LLM Support**: Integrates with multiple LLM providers through `langchain`, including:
    *   Google Gemini (`langchain-google-genai`)
    *   Groq (`langchain-groq`)
    *   Ollama (`langchain-ollama`)
*   **Web-Based Interface**: Provides a user-friendly web interface built with Streamlit.
*   **Local LLM Testing**: Includes scripts for testing with local LLMs using Ollama (`test_ollama.py`).

## Tech Stack

*   **Frontend**: Streamlit
*   **Backend**: Python
*   **AI Frameworks**:
    *   `crewai`
    *   `langchain`
*   **LLM Integrations**:
    *   Google Gemini
    *   Groq
    *   Ollama

## Getting Started

### Prerequisites

*   Python 3
*   An API key for the desired LLM provider (e.g., Google, Groq).
*   [Ollama](https://ollama.ai/) installed for local LLM testing.

### Installation

1.  Clone the repository:
    ```bash
    git clone <repository-url>
    cd foundry_ai
    ```

2.  Install the dependencies:
    ```bash
    pip install -r requirements.txt
    ```

3.  Set up your environment variables:
    *   Create a `.env` file in the root of the project.
    *   Add your API keys to the `.env` file (e.g., `GOOGLE_API_KEY=your-key`).

4.  Run the application:
    ```bash
    streamlit run src/app.py
    ```

## Project Structure

```
.
├── .streamlit/       # Streamlit configuration
├── src/              # Source code
│   ├── app.py        # Streamlit frontend
│   ├── agents.py     # CrewAI agent definitions
│   ├── tasks.py      # CrewAI task definitions
│   └── tools.py      # Custom tools for agents
├── venv/             # Python virtual environment
├── workspace/        # Workspace for AI agents
├── .gitignore
├── requirements.txt  # Python dependencies
└── test_ollama.py    # Script for testing with Ollama
```
