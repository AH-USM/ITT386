# load packages ----------------------------------------------------------------
import re
import urllib.robotparser as robotparser
from urllib.parse import urljoin

import pandas as pd
import requests
from bs4 import BeautifulSoup

# check permission -------------------------------------------------------------
rp = robotparser.RobotFileParser()
rp.set_url("https://collections.ed.ac.uk/robots.txt")
rp.read()
print("Allowed to scrape:", rp.can_fetch("*", "https://collections.ed.ac.uk/art"))

# set url ----------------------------------------------------------------------
first_url = (
    "https://collections.ed.ac.uk/art/search/*:*/"
    "Collection:%22edinburgh+college+of+art%7C%7C%7CEdinburgh+College+of+Art%22"
    "?offset=0"
)

# read first page --------------------------------------------------------------
response = requests.get(first_url, timeout=30)
soup = BeautifulSoup(response.text, "html.parser")
items = soup.select(".iteminfo")

# scrape titles ----------------------------------------------------------------
titles = [re.sub(r"\s+", " ", item.select_one("h3 a").get_text(strip=True))
          for item in items]

# scrape links -----------------------------------------------------------------
hrefs = [item.select_one("h3 a")["href"] for item in items]
print(hrefs)

# scrape artists ---------------------------------------------------------------
artists = []
for item in items:
    node = item.select_one(".artist")
    artists.append(node.get_text(strip=True) if node else None)

# Fill in each ___ below, then remove the # at the start of the line.

# question 1: complete the links -----------------------------------------------
base = "https://collections.ed.ac.uk/art/"
# links = [urljoin(base, ___) for href in hrefs]

# question 3: put together in a data frame -------------------------------------
# first_ten = pd.DataFrame({"title": ___, "artist": ___, "link": ___})
# print(first_ten)

# question 4: scrape the second ten pieces -------------------------------------
# second_url = "___"
# second_ten = ___
