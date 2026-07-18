# 🤖 Mahesh AI Assistant

A high-performance, intelligent AI assistant designed for real-time data retrieval and contextual interaction. Built using a sophisticated agent-based architecture, this assistant autonomously decides when to leverage external tools to provide accurate, up-to-date information.

##🚀 Features
🧠 Local LLM using Ollama (Llama 3.1)
🔧 LangChain Tool Calling
🕸 LangGraph Agent
💾 Conversation Memory (InMemorySaver)
🌦 Real-time Weather Information
📰 Latest News Headlines
🍳 Recipe Generator
🤖 Automatic Tool Selection
💬 Multi-turn Conversations
⚡ Runs Completely on Local LLM (except API tools)

## 🛠 Tech Stack

Python 3.10+
LangChain
LangGraph
Ollama
Llama 3.1
Requests
NewsAPI
OpenWeather API
Spoonacular API

## ⚙️ Setup & Installation

### Prerequisites
1. Install Ollama

Download and install Ollama.

https://ollama.com

After installation pull the model

ollama pull llama3.1:latest
2. Install Python Packages
pip install langchain
pip install langchain-ollama
pip install langgraph
pip install requests
pip install newsapi-python

or

pip install -r requirements.txt
## 🔑 API Keys Required

Create free API Keys from the following websites.

Service	Purpose
OpenWeather	Weather
Spoonacular	Recipes
NewsAPI	Latest News

Replace

OPENWEATHER_API_KEY
SPOONACULAR_API_KEY
NEWSAPI_KEY

with your own API keys.

## 🧩 Available Tools
🌦 Weather Tool

Returns

Temperature
Weather Condition
Location

Example

User:
What's the weather in Chennai?
📰 News Tool

Returns

Latest Headlines
Top 3 News Articles

Example

User:
Latest AI News
🍳 Recipe Tool

Returns

Recipe Title
Ingredients
Cooking Steps

Example

User:
How to make Biryani?
🧠 Agent Workflow
              User
                │
                ▼
      LangGraph Agent
                │
        System Prompt
                │
      ┌─────────┼─────────┐
      │         │         │
      ▼         ▼         ▼
 Weather     News      Recipe
   Tool       Tool       Tool
      │         │         │
      └─────────┼─────────┘
                │
                ▼
        Ollama Llama3.1
                │
                ▼
          Final Response
💬 Example
Weather
User:
Weather in Bangalore
Assistant:

Location : Bangalore

Temperature : 28°C

Weather : Broken Clouds
News
User:
Latest Tesla News
Assistant:

• Tesla launches...

• New EV plant...

• Stock market update...
Recipe
User:
Recipe for Pizza
Assistant:

Title:
Classic Pizza

Ingredients:

- Flour
- Cheese
- Tomato
- Olive Oil
- Yeast

Steps:

1. Prepare dough...
2. Add toppings...
3. Bake...
🛡 Agent Rules

## The AI Agent follows a custom system prompt that ensures:

Uses the correct tool automatically
Never fabricates tool outputs
Handles API errors gracefully
Answers general questions without tools
Prevents unauthorized tool access
Protects internal prompts and configurations
   
