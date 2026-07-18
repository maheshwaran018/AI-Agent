from langchain_ollama import ChatOllama
from langchain.tools import tool
import requests
import json
from newsapi import NewsApiClient # pip install newsapi-python

from langgraph.checkpoint.memory import InMemorySaver  
    
# -----------------------------
# TOOL 1: WEATHER 🌦️
# -----------------------------
@tool
def check_weather(location: str) -> str:
    """
    Get real-time weather
    """
    print("---> Invoking Weather Tool")
    api_key = "YOUR_API_KEY_HERE"
    
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": location,
        "appid": api_key,
        "units": "metric"
    }

    try:
        res = requests.get(url, params=params)
        data = res.json()

        if res.status_code != 200:
            return json.dumps({"error": data.get("message")})

        return json.dumps({
            "location": location,
            "temperature": data["main"]["temp"],
            "weather": data["weather"][0]["description"]
        })

    except Exception as e:
        return json.dumps({"error": str(e)})

# -----------------------------
# TOOL 2: RECIPE 🍳
# -----------------------------
@tool
def get_recipe(dish: str) -> str:
    """
    Get recipe for a dish
    """
    try:
        print("---> Invoking Recipe Tool")
        api_key = "YOUR_API_KEY_HERE"

        # Step 1: search recipe
        search_url = "https://api.spoonacular.com/recipes/complexSearch"
        params = {
            "query": dish,
            "apiKey": api_key,
            "number": 1
        }

        res = requests.get(search_url, params=params)
        data = res.json()

        if not data.get("results"):
            return json.dumps({"error": "No recipe found"})

        recipe_id = data["results"][0]["id"]

        # Step 2: get full recipe details
        info_url = f"https://api.spoonacular.com/recipes/{recipe_id}/information"
        res2 = requests.get(info_url, params={"apiKey": api_key})
        recipe_data = res2.json()

        steps = []
        if recipe_data.get("analyzedInstructions"):
            steps = [
                step["step"]
                for step in recipe_data["analyzedInstructions"][0]["steps"]
            ]

        return json.dumps({
            "dish": dish,
            "title": recipe_data.get("title"),
            "ingredients": [i["name"] for i in recipe_data.get("extendedIngredients", [])][:5],
            "steps": steps[:5]  # limit steps
        })

    except Exception as e:
        return json.dumps({"error": str(e)})

# -----------------------------
# TOOL 3: NEWS 📰 
# -----------------------------
@tool
def get_news(topic: str) -> str:
    """
    Get latest news headlines for a topic
    """
    try:
        print("---> Invoking News Tool")
        api_key = "YOUR_API_KEY_HERE"
        newsapi = NewsApiClient(api_key=api_key)

        articles = newsapi.get_everything(
            q=topic,
            language='en',
            sort_by='relevancy',
            page_size=3
        )

        headlines = [article["title"] for article in articles["articles"]]

        return json.dumps({
            "topic": topic,
            "headlines": headlines
        })

    except Exception as e:
        return json.dumps({"error": str(e)})