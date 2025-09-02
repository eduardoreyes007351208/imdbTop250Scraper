#import libraries for program
import requests
from bs4 import BeautifulSoup

# global variables for scraping web page
URL = 'https://www.imdb.com/chart/top/'
headers = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64; rv:137.0) Gecko/20100101 Firefox/137.0'}

page = requests.get(URL, headers=headers)
soup = BeautifulSoup(page.content, 'html.parser')
movieArray = []

def createMovieArray(movie):
    movieArray.append(movie)
  
def getMovies():
    titles = soup.find_all('h3', class_='ipc-title__text')
    for title in titles:
        createMovieArray(title.get_text())
    
def readFile():
    print()

def writeFile():
    print()
    
def quitProgram():
    print('Goodbye!')

def initProgram():
    userInput = input("Would you like to write to file, read from file, or quit?: ")
    
getMovies()
print(movieArray)
      