date = input("Which year do you want to travel to? Type the date in this format YYYY-MM-DD\n")

import requests
from bs4 import BeautifulSoup

URL = f"https://appbrewery.github.io/bakeboard-hot-100/{date}/"
header = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36"}

response = requests.get(URL, headers=header)
print(response.status_code)

soup = BeautifulSoup(response.text, "html.parser")
song_names = [tag.getText().strip() for tag in soup.select("h3")]
print(len(song_names))
print(song_names)