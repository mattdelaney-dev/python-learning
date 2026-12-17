import requests
from bs4 import BeautifulSoup

URL = "https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/"

# Write your code below this line 👇

# list them in order from 1 in a movies.txt file

response = requests.get(URL)

top_100_web = response.text

soup = BeautifulSoup(top_100_web, "html.parser")
movies_text = soup.find_all("h3", class_="title")
movies_titles = [movies.getText() for movie in movies_text]
movies = movies_titles[::-1]

with open("movies.txt", mode="w") as file:
    for movie in movies:
        file.write(f"{movie}\n")