import requests
from ytmusicapi import YTMusic
from bs4 import BeautifulSoup

date = input('What year would you like to travel to? Type the date in this format YYYY-MM-DD:\n') # 2020-08-15

#========================Request for the raw HTML file from the bakeboard url for the specified day===============
BAKE_BOARD_URL = f"https://appbrewery.github.io/bakeboard-hot-100/{date}/"
response = requests.get(url=BAKE_BOARD_URL)
response.raise_for_status()

raw_html = response.text

#========================Parse the HTML file using BeautifulSoup for required information. Title of songs=========
soup = BeautifulSoup(raw_html, "html.parser")
song_titles = [title.getText() for title in soup.find_all(name="h3", class_="chart-entry__title")]
#print(song_titles)

#========================Create the youtube music empty playlist==================================================
yt = YTMusic("browser.json")
response = yt.create_playlist(title=f"{date} Billboard 100",
                   description="Reminisce the date. Let's go back in time with music.",
                   privacy_status="PRIVATE")
print(response) # Returns playlist ID if successful

PLAY_LIST_ID = "PLGlupE_jie_M"
#=========================Search and add songs to the playlist====================================================
for song_title in song_titles:
    try:
        searches = yt.search(query=song_title, filter='songs',limit=1)
        video_id = searches[0]['videoId']
        status = yt.add_playlist_items(playlistId=PLAY_LIST_ID, videoIds=[video_id])
        print(f"{song_title} added to the playlist!")
    except IndexError:
        print("No video/video ID found for this song")
        continue

print('Done')

