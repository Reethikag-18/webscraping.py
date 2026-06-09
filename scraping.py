import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

base_url = "https://www.example.com"

artist_links = [
    "/ivete-sangalo/",
    "/chiclete-com-banana/",
    "/banda-eva/"
]

artists_data = []

for link in artist_links:
    url = base_url + link

    try:
        response = requests.get(url, headers={
            "User-Agent": "Mozilla/5.0"
        })

        if response.status_code == 200:
            soup = BeautifulSoup(response.text, "html.parser")


            artist_name = soup.find("h1").text.strip()

            genres = "N/A"
            genre_tag = soup.find("div", class_="genre")
            if genre_tag:
                genres = genre_tag.text.strip()

            popularity = "N/A"
            popularity_tag = soup.find("span", class_="popularity")
            if popularity_tag:
                popularity = popularity_tag.text.strip()

            artists_data.append({
                "Artist": artist_name,
                "Genres": genres,
                "Popularity": popularity,
                "Link": link
            })

            print(f"Scraped: {artist_name}")

        time.sleep(1)

    except Exception as e:
        print(f"Error scraping {url}: {e}")


df = pd.DataFrame(artists_data)


df.to_csv("custom_artists_dataset.csv", index=False)

print("Dataset saved successfully!")