from bs4 import BeautifulSoup
import requests

response = requests.get(url="https://appbrewery.github.io/news.ycombinator.com/")
ynews_html = response.text

soup = BeautifulSoup(ynews_html, "html.parser")

articles = soup.find_all(name="a", class_="storylink")
article_texts = [article.getText() for article in articles]
article_links = [article.get("href") for article in articles]
article_upvotes = [int(upvote.getText().split(' ')[0]) for upvote in soup.find_all(name="span", class_="score")]


#print(article_upvotes)
#print(article_links)
#print(article_texts)

largest_upvote_index = article_upvotes.index(max(article_upvotes))
top_article_link = article_links[largest_upvote_index]
top_article_text = article_texts[largest_upvote_index]

print(top_article_text)
print(top_article_link)