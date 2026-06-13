# Movie Explorer

A Python command-line application that searches movies using the OMDb API and lets you save your favorite movies to a local wishlist.

## Features

* Search movies by title
* View movie details such as:

  * Title
  * Release date
  * Director
  * Actors
  * Plot
  * IMDb rating
  * Genre
* Add movies to a wishlist
* Display saved wishlist movies
* Delete movies from the wishlist
* Store API key safely using a `.env` file

## Technologies Used

* Python
* Requests
* python-dotenv
* OMDb API
* File handling

## How It Works

1. The user searches for a movie title.
2. The app sends a request to the OMDb API.
3. The app displays the movie details.
4. The user can save the movie and plot to a local wishlist file.
5. Saved movies can later be displayed or deleted from the wishlist.

## Setup

### 1. Clone the repository

```bash
git clone <your-repo-link>
cd <your-repo-folder>
```

### 2. Install dependencies

```bash
pip install requests python-dotenv
```

### 3. Create a `.env` file

Create a file named `.env` in the project folder and add:

```env
API_KEY=your_omdb_api_key
API_URL=http://www.omdbapi.com/
```

### 4. Run the program

```bash
python main.py
```

## Usage

When the program starts, choose one of the following options:

* Search movies
* Show wishlist
* Delete movies from wishlist
* Exit

## Project Structure

```text
MovieExplorer/
│
├── main.py
├── .env
├── Wishlist_movies.txt
├── .gitignore
└── README.md
```

## Notes

* Do not upload your `.env` file to GitHub.
* Add `.env` to `.gitignore` to keep your API key private.
* If the wishlist file does not exist yet, it will be created after the first save.

## What I Learned

This project helped me practice:

* Working with APIs
* Reading JSON data
* Using environment variables
* File handling
* Writing and deleting structured text data
* Debugging and problem solving

## Future Improvements

* Add search within wishlist
* Add edit/update wishlist item
* Save wishlist data in JSON format
* Add a better menu interface
* Add posters or extra movie metadata

## Author

Prasheek Wankhede
