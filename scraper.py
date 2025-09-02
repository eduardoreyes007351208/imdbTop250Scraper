#import libraries for program
import requests
from bs4 import BeautifulSoup
from pathlib import Path

# global variables for scraping web page
URL = 'https://www.imdb.com/chart/top/'
headers = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64; rv:137.0) Gecko/20100101 Firefox/137.0'}

page = requests.get(URL, headers=headers)
soup = BeautifulSoup(page.content, 'html.parser')
movieArray = []
filePath = Path('./movieList.txt')

def createMovieArray(movie):
    movieArray.append(movie)
  
def getMovies():
    titles = soup.find_all('h3', class_='ipc-title__text')
    for title in titles:
        createMovieArray(title.get_text())
    
def readFile():
    if filePath.exists():
        print('Reading file...\n')
        with open('./movieList.txt') as f:
            print(f.read())
        initProgram()
    else:
        print('The file movieList does not exits! Could not read from it.\n')
        initProgram()

def writeFile():
    print('Writing File...')
    getMovies()
    if filePath.exists():
        with open('movieList.txt', 'w') as f:
            f.write('')
        for movie in movieArray:
            with open('movieList.txt', 'a') as f:
                f.write(f"{movie}\n")
    else:
        for movie in movieArray:
            with open('movieList.txt', 'a') as f:
                f.write(f"{movie}\n")
    print('Writing Complete!')
    initProgram()
    
def quitProgram():
    print('Goodbye!')

def initProgram():
    userInput = input("Would you like to write to file, read from file, or quit? (Type w, r, or q): ")
    
    if userInput == 'w':
        writeFile()
    elif userInput == 'r':
        readFile()
    elif userInput == 'q':
        quitProgram()
    else:
        print('Invalid Input!\n')
        initProgram()

initProgram()
      