# YouTube Music Playlist Generator 🎵

A Python project that automatically creates a YouTube Music playlist based on the **Billboard Hot 100 chart** from a date of your choice.

Simply provide a date, and the program retrieves the 100 songs that appeared on the Billboard Hot 100 chart on that day, searches for them on YouTube Music, and adds them to a newly created playlist.

## Features

- Retrieve the HTML content of a website using `requests`.
- Scrape the Billboard Hot 100 chart using `BeautifulSoup`.
- Extract the top 100 song titles for a specified date.
- Create a new YouTube Music playlist using `ytmusicapi`.
- Search for each song on YouTube Music.
- Automatically add the songs to the newly created playlist.

## Technologies Used

- **Python**
- **Requests** – Fetching website HTML content.
- **BeautifulSoup** – Parsing HTML and extracting song titles.
- **ytmusicapi** – Searching for songs and managing YouTube Music playlists.

## How It Works

1. Enter a date of your choice.
2. The program sends an HTTP request to retrieve the webpage containing the Billboard Hot 100 chart for that date.
3. BeautifulSoup parses the HTML and extracts the 100 song titles.
4. `ytmusicapi` creates a new playlist on your YouTube Music account.
5. The program searches for each song and adds the matching results to the playlist.

## Installation

1. Clone the repository:

   ```bash
   git clone <repository-url>
   ```

2. Navigate to the project directory:

   ```bash
   cd <project-folder>
   ```

3. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Configure `ytmusicapi` authentication using its [official documentation](https://ytmusicapi.readthedocs.io/).

## Usage

Run the main Python file:

```bash
python main.py
```

Follow the prompts to enter your preferred date and let the program generate your playlist.

## What I Learned

Through this project, I practised:

- Making HTTP requests and working with webpage responses.
- Web scraping and navigating HTML structures with BeautifulSoup.
- Extracting and processing data from websites.
- Working with third-party APIs.
- Automating playlist creation and song searches using Python.

---