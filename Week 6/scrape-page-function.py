# load packages ----------------------------------------------------------------
import re
from urllib.parse import urljoin

import pandas as pd
import requests
from bs4 import BeautifulSoup

base = "https://collections.ed.ac.uk/art/"

# function: scrape_page --------------------------------------------------------
# Fill in each ___ . Use the url argument, not first_url or second_url.

def ___(url):

    # read page
    response = requests.get(___, timeout=30)
    soup = BeautifulSoup(response.text, "html.parser")
    items = soup.select(".iteminfo")

    # scrape titles
    titles = ___

    # scrape links
    links = ___

    # scrape artists
    artists = ___

    # create and return data frame
    return pd.DataFrame({___})

# test the function ------------------------------------------------------------
root_url = (
    "https://collections.ed.ac.uk/art/search/*:*/"
    "Collection:%22edinburgh+college+of+art%7C%7C%7CEdinburgh+College+of+Art%22"
    "?offset="
)
first_url = root_url + "0"
second_url = root_url + "10"

print(scrape_page(first_url))
print(scrape_page(second_url))
