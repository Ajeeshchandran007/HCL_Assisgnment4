import pandas as pd
import sys
from pathlib import Path

class MovieRecommender:
    def __init__(self, file_path):
        self.file_path = file_path
        self.movies_df = None

    def load_movies(self):
        """Load movies from CSV file with error handling."""
        try:
            if not Path(self.file_path).exists():
                raise FileNotFoundError(f"Movie database file '{self.file_path}' not found!")
            
            self.movies_df = pd.read_csv(self.file_path)
            
            # Validate required columns
            required_columns = {'title', 'genre', 'rating'}
            if not all(col in self.movies_df.columns for col in required_columns):
                raise ValueError("CSV file must contain 'title', 'genre', and 'rating' columns!")
            
            # Validate data types
            if not pd.to_numeric(self.movies_df['rating'], errors='coerce').notna().all():
                raise ValueError("All ratings must be valid numbers!")
            
            # Clean up data
            self.movies_df['genre'] = self.movies_df['genre'].str.strip()
            
        except pd.errors.EmptyDataError:
            raise ValueError("The CSV file is empty!")
        except pd.errors.ParserError:
            raise ValueError("Error parsing CSV file. Please check the file format!")

    def get_available_genres(self):
        """Get sorted list of unique genres."""
        if self.movies_df is None:
            return []
        return sorted(self.movies_df['genre'].unique())

    def get_top_movies_by_genre(self, genre, n=5):
        """Get top N movies for a specific genre with error handling."""
        if self.movies_df is None:
            return pd.DataFrame()

        # Case-insensitive genre matching
        genre_movies = self.movies_df[self.movies_df['genre'].str.lower() == genre.lower()]
        
        if genre_movies.empty:
            return pd.DataFrame()
        
        # Sort by rating and then by title for movies with same rating
        return genre_movies.sort_values(['rating', 'title'], 
                                      ascending=[False, True]).head(n)

def print_separator():
    """Print a separator line."""
    print("\n" + "="*50 + "\n")

def main():
    try:
        # Initialize recommender
        recommender = MovieRecommender('movies.csv')
        
        # Load movies data
        print("Loading movie database...")
        recommender.load_movies()
        
        while True:
            print_separator()
            
            # Get and display available genres
            genres = recommender.get_available_genres()
            print("Available genres:")
            print(", ".join(genres))
            
            # Get user input
            print_separator()
            print("Enter 'q' to quit")
            genre = input("Enter a genre to get recommendations: ").strip()
            
            if genre.lower() == 'q':
                print("\nThank you for using Movie Recommender!")
                break
            
            # Validate genre
            if genre.lower() not in [g.lower() for g in genres]:
                print(f"\nError: '{genre}' is not a valid genre!")
                print("Please choose from the available genres listed above.")
                continue
            
            # Get recommendations
            top_movies = recommender.get_top_movies_by_genre(genre)
            
            print_separator()
            print(f"Top {len(top_movies)} movies in {genre} genre:")
            
            if top_movies.empty:
                print(f"No movies found in the {genre} genre.")
            else:
                # Display results with formatted output
                for idx, (_, movie) in enumerate(top_movies.iterrows(), 1):
                    print(f"{idx}. {movie['title']:<40} Rating: {movie['rating']:.1f}")
            
    except Exception as e:
        print(f"\nError: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
