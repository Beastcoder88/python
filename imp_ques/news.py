# import requests
# import json

# query = input("What type of news are you interested in? ")
# url = f"https://newsapi.org/v2/everything?q={query}&from=2023-01-28&sortBy=publishedAt&apiKey=dbe57b028aeb41e285a226a94865f7a7"
# r = requests.get(url)
# news = json.loads(r.text)
# # print(news, type(news))
# for article in news["articles"]:
#   print(article["title"])
#   print(article["description"])
#   print("--------------------------------------")
import requests

API_KEY = "4560af17c6ce40e28c2fb3e3c425620c"  # Replace with your actual key
BASE_URL = "https://newsapi.org/v2/top-headlines"

def get_news(topic, country="in"):
    params = {
        "apiKey": API_KEY,
        "q": topic,
        "country": country,
        "pageSize": 5  # Limit to 5 articles
    }
    response = requests.get(BASE_URL, params=params)
    data = response.json()

    if data["status"] == "ok":
        for i, article in enumerate(data["articles"], start=1):
            print(f"\n📰 Article {i}")
            print(f"Title: {article['title']}")
            print(f"Source: {article['source']['name']}")
            print(f"URL: {article['url']}")
    else:
        print("Error fetching news:", data.get("message"))

# Example usage
topic = input("Enter a topic (e.g., technology, sports, politics): ")
get_news(topic)