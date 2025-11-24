from bs4 import BeautifulSoup
from requests import get

MOVIES_ENDPOINT = 'https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/'

movies_respose = get(url=MOVIES_ENDPOINT)

if movies_respose.status_code == 200:
  response = movies_respose.text

  soup = BeautifulSoup(response, "html.parser")
  
  heading_tags = soup.find_all(name="h3", class_="title")
  titles = [title.getText() for title in heading_tags]

  for title in titles:
    entry = title.split(')')

    if len(entry) < 2:
        print(f"Skipping invalid entry: {title}")
        continue

    number = entry[0].strip()
    name = entry[1].strip()

    try:
        with open('./movies.txt', 'a') as file:
            file.write(f"{number} {name}\n")
    except Exception as e:
        print(f"Error writing to file for {title}: {e}")

else:
  movies_respose.raise_for_status()
