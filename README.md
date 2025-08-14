# Movie Recommendation System

A simple Python program that recommends top-rated movies based on genre selection.

## Features

- Loads movie data from a CSV file
- Displays available genres
- Returns top 5 highest-rated movies in the selected genre
- Handles cases where there are fewer than 5 matches
- Shows movie titles with their ratings

## Requirements

- Python 3.x
- pandas library

## Usage

1. Make sure you have the required movies.csv file in the same directory as the script
2. Run the script:
   ```
   py.exe movie_recommender.py or
   py.exe movie_recommender_enhanced.py
   
   ```
3. When prompted, enter a genre from the displayed list of available genres
4. The program will show the top 5 (or fewer) highest-rated movies in that genre

## Data Format

The program expects a CSV file named `movies.csv` with the following columns:
- title: The name of the movie
- genre: The genre of the movie
- rating: The movie's rating (numerical value)

