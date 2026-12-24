import requests
from bs4 import BeautifulSoup

#=============SAVE THE HTML FILE LOCALLY=========================
response = requests.get(url="https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/")
with open("response.html", "w", encoding="utf-8") as file:
    file.write(response.text)

#=============USE SAVED FILE TO PARSE AND CREATE LIST=============
with open("response.html", "r", encoding="utf-8") as file:
    empire_films = file.read()

soup = BeautifulSoup(empire_films, features="html.parser")
movie_titles = [title.getText() for title in soup.find_all(name="h3", class_="title")]
ordered_titles = movie_titles[::-1]


with open("movies.txt", "w", encoding="utf-8") as file:
    for title in ordered_titles:
        file.write(title + "\n")


