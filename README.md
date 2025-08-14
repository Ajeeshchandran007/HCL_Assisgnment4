# Movie Recommendation System

A Python program that recommends movies based on genre selection, available in three versions with increasing functionality.

## Versions

### 1. Basic Version (`movie_recommender.py`)
- Simple genre-based filtering
- Shows top 5 movies by rating
- Basic error handling

### 2. Enhanced Version (`movie_recommender_enhanced.py`)
- Improved error handling
- Case-insensitive genre matching
- Continuous operation (run until quit)
- Better formatted output
- Secondary sorting by title

### 3. Advanced Version (`movie_recommender_advanced.py`)
- Full menu-driven interface
- Genre statistics (count, average rating, rating range)
- Filter movies by minimum rating
- Comprehensive error handling
- Detailed movie information display
- Advanced data validation

## Features

Basic Features (All Versions):
- Loads movie data from a CSV file
- Displays available genres
- Returns top 5 highest-rated movies in the selected genre
- Handles cases where there are fewer than 5 matches
- Shows movie titles with their ratings

Advanced Features (Advanced Version):
- Genre statistics and analytics
- Rating-based filtering
- Multiple sorting options
- Data validation and cleaning
- Interactive menu system

## Requirements

- Python 3.x
- pandas library

## Usage

### Basic Version
```bash
python movie_recommender.py
```
- Simply enter a genre when prompted
- View top 5 movies in that genre

### Enhanced Version
```bash
python movie_recommender_enhanced.py
```
- Enter a genre when prompted
- Use 'q' to quit the program
- Case-insensitive genre matching

### Advanced Version
```bash
python movie_recommender_advanced.py
```
Menu Options:
1. Get recommendations by genre
2. Show all movies above rating
3. Show genre statistics
4. Quit

## Data Format

The program expects a CSV file named `movies.csv` with the following columns:
- title: The name of the movie
- genre: The genre of the movie
- rating: The movie's rating (numerical value)
