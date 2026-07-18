# 🤖 Mahesh AI Assistant

A high-performance, intelligent AI assistant designed for real-time data retrieval and contextual interaction. Built using a sophisticated agent-based architecture, this assistant autonomously decides when to leverage external tools to provide accurate, up-to-date information.

## 🌟 Key Features

*   **Intelligent Tool Routing**: Seamlessly switches between specialized tools for weather, news, and recipes based on user intent.
*   **Persistent Memory**: Implements a SQLite-backed persistence layer to maintain conversation history across sessions, ensuring the AI remembers previous context.
*   **Award-Winning UI**: Features a modern, vibrant dark-mode interface with custom CSS animations, gradients, and a responsive design powered by Tailwind CSS.
*   **State-of-the-Art LLM**: Powered locally by Llama 3.1 via Ollama, ensuring privacy and fast, efficient local inference.
*   **Production-Ready Backend**: Structured as a robust Django service with clean separation between AI logic, tool definition, and web views.

## 🛠 Tech Stack

*   **Backend**: Django (Python)
*   **LLM Engine**: Ollama (Llama 3.1)
*   **Agent Framework**: LangChain & LangGraph
*   **Frontend**: Tailwind CSS & Vanilla JavaScript
*   **Database**: SQLite (for chat memory)

## ⚙️ Setup & Installation

### Prerequisites
1. **Ollama**: [Download and install Ollama](https://ollama.com).
2. **Pull the model**:
   ```bash
   ollama pull llama3.1
   
