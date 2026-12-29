# load packages ----------------------------------------------------------------
import re
import time
from pathlib import Path
from urllib.parse import urljoin

import pandas as pd
import requests
from bs4 import BeautifulSoup

base = "https://collections.ed.ac.uk/art/"

# paste your finished scrape_page() function here ------------------------------


# list of urls to be scraped ---------------------------------------------------
# Fill in each ___ .
root_url = (
    "https://collections.ed.ac.uk/art/search/*:*/"
    "Collection:%22edinburgh+college+of+art%7C%7C%7CEdinburgh+College+of+Art%22"
    "?offset="
)

n_pieces = ___
offsets = range(___, ___, ___)
urls = [f"{root_url}{offset}" for offset in offsets]
print(len(urls))

# scrape the pages and combine them --------------------------------------------
# Test with urls[:3] first. When that works, change it to urls.
pages = []
for url in urls[:3]:
    pages.append(___)
    time.sleep(1)

uoe_art = pd.concat(___, ignore_index=True)

# write out data frame ---------------------------------------------------------
Path("data").mkdir(exist_ok=True)
uoe_art.to_csv("data/uoe_art.csv", index=False)
