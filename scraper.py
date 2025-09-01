#import libraries for program
import requests
from bs4 import BeautifulSoup

# variables for scraping web page
URL = 'https://www.imdb.com/chart/top/'
headers = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64; rv:137.0) Gecko/20100101 Firefox/137.0'}


page = requests.get(URL, headers=headers)

soup = BeautifulSoup(page.content, 'html.parser')

print(soup.prettify())