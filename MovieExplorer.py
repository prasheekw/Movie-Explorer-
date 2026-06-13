import requests
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("API_KEY")
api_url = os.getenv("API_URL")

if not os.path.exists("Wishlist_movies.txt"):
    open("Wishlist_movies.txt", "w").close()

def search_movies():
    moviename = input("Search the movie name: ")
    params = {
        'apikey': api_key,
        't': moviename
    }

    response = requests.get(api_url, params=params)
    info = response.json()

    if info['Response'] != 'False':
        print("------------------")
        print(f"Title: {info['Title']}")
        print(f"Released: {info['Released']}")
        print(f"Director: {info['Director']}")
        print(f"Actors: {info['Actors']}")
        print(f"Plot: {info['Plot']}")
        print(f"IMDBRating: {info['imdbRating']}")
        print(f"Genre: {info['Genre']}")
        print("------------------")
    else:
        print(info['Error'])

    return info

def save_movie(info):

    while True:
        add_to_wishlist = input("Add to wishlist? Y/N: ").lower().strip()
        if add_to_wishlist == 'y':
            with open('Wishlist_movies.txt', 'a') as mn:
                mn.write(f"Movie: {info['Title']}\nPlot: {info['Plot']}\n")
                mn.write("\n")
            break
        elif add_to_wishlist == 'n':
            break
        else:
            print("Invalid Character! please choose Y/N to add to wishlist")
            continue

def delete_movie():
    while True:
        with open('Wishlist_movies.txt', 'r') as read:
            lines = read.readlines()
            if not lines:
                print("Wishlist is empty!")
                return
            for line in lines:
                if 'Movie:' in line:
                    moviename = line.strip().split('\n')[0]
                    print(moviename.split(':')[1])
            break
    search_name = input("Enter the movie name you want to delete: ").title()    
    with open('Wishlist_movies.txt', 'r') as read:
        lines = read.read()
        blocks = lines.strip().split("\n\n")
        remove = ""
        for block in blocks:
            if f'Movie: {search_name}' in block:
                remove = block
    if remove:
        with open('Wishlist_movies.txt', 'w') as file:
            blocks.remove(remove)
            file.write("\n\n".join(blocks))
    else:
        print("Movie Not Found!!")

def main():
    while True:
        choice = input("Enter choice: \n1.search movies\n2.show wishlist\n3.delete movies from wishlist\n4.exit\n")
        match(choice):
            case "1":
                info = search_movies()
                
                if info['Response'] != 'False':
                    save_movie(info)
            case "2":
                with open('Wishlist_movies.txt', 'r') as read:
                    lines = read.readlines()
                    if lines:
                        for line in lines:
                            print(line)
                    else:
                        print("Wishlist is Empty!")
            case "3":
                delete_movie()
            case "4":
                break
            case _:
                print("Invalid input, please give valid input within the range of 1 to 3")
                continue

if __name__ == '__main__':
    main()