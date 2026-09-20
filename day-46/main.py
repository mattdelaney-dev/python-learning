from bs4 import BeautifulSoup
import requests

traveltodate = input("Which year do you want to travel to? Type the " \
"date in this formt YYYY-MM-DD\n")

URL = f"https://appbrewery.github.io/bakeboard-hot-100/{traveltodate}"

response = requests.get(URL)
music_html = response.text

soup = BeautifulSoup(music_html, "html.parser")

music_text = soup.find_all(name="h3", class_="chart-entry__title")

song_titles = []
for music in music_text:
    title = music.get_text()
    song_titles.append(title)

print(song_titles)